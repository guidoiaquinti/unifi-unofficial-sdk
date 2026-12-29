use futures_util::stream::{self, BoxStream, StreamExt};
use serde::de::DeserializeOwned;
use tokio_tungstenite::{
    tungstenite::{
        protocol::{Role, WebSocketConfig},
        Message,
    },
    WebSocketStream,
};

use super::{
    http::{Request, Transport},
    Error, Result,
};

const MAX_MESSAGE: usize = 16 << 20;

struct State<'a> {
    transport: &'a Transport,
    request: Request,
    socket: Option<WebSocketStream<reqwest::Upgraded>>,
    failures: u32,
    done: bool,
}

/// Yields events until the stream is dropped. A lost connection is opened again, up to the retry
/// limit in a row. Events sent while it was down are lost.
pub(crate) fn open_stream<T>(transport: &Transport, request: Request) -> BoxStream<'_, Result<T>>
where
    T: DeserializeOwned + Send + 'static,
{
    let state = State {
        transport,
        request,
        socket: None,
        failures: 0,
        done: false,
    };
    stream::unfold(state, |mut state| async move {
        if state.done {
            return None;
        }
        let result = state.next().await.and_then(|data| {
            serde_json::from_slice(&data)
                .map_err(|error| Error::Decode(format!("event: {}", state.transport.hide_key(&error.to_string()))))
        });
        state.done = result.is_err();
        Some((result, state))
    })
    .boxed()
}

impl State<'_> {
    async fn next(&mut self) -> Result<Vec<u8>> {
        loop {
            let error = match self.receive().await {
                Ok(data) => {
                    self.failures = 0;
                    return Ok(data);
                }
                Err(error) => error,
            };
            self.socket = None;
            let permanent = match &error {
                Error::Api(api) => !api.is_temporary(),
                Error::Configuration(_) => true,
                _ => false,
            };
            if permanent || self.failures >= self.transport.retry.max_retries {
                return Err(error);
            }
            tokio::time::sleep(self.transport.retry.delay(self.failures)).await;
            self.failures += 1;
        }
    }

    async fn receive(&mut self) -> Result<Vec<u8>> {
        if self.socket.is_none() {
            let upgraded = self.transport.upgrade(&self.request).await?;
            let config = WebSocketConfig::default().max_message_size(Some(MAX_MESSAGE));
            self.socket = Some(WebSocketStream::from_raw_socket(upgraded, Role::Client, Some(config)).await);
        }
        let interrupted = |reason: &str| Error::Transport(format!("the event stream was interrupted: {reason}"));
        let socket = self.socket.as_mut().ok_or_else(|| interrupted("not connected"))?;
        loop {
            match socket.next().await {
                Some(Ok(Message::Text(text))) => return Ok(text.as_bytes().to_vec()),
                Some(Ok(Message::Binary(data))) => return Ok(data.to_vec()),
                Some(Ok(Message::Ping(_) | Message::Pong(_) | Message::Frame(_))) => {}
                Some(Err(error)) => return Err(interrupted(&error.to_string())),
                Some(Ok(Message::Close(_))) | None => return Err(interrupted("the server closed it")),
            }
        }
    }
}
