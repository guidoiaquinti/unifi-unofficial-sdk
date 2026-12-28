use std::{collections::HashSet, future::Future};

use futures_util::stream::{self, BoxStream, StreamExt, TryStreamExt};

use super::{Error, Result};

pub(crate) fn iterate_token<'a, T, F, Fut>(fetch: F) -> BoxStream<'a, Result<T>>
where
    T: Send + 'a,
    F: Fn(Option<String>) -> Fut + Send + 'a,
    Fut: Future<Output = Result<(Vec<T>, Option<String>)>> + Send + 'a,
{
    let start = (fetch, None, HashSet::new(), false);
    stream::unfold(start, |(fetch, token, mut seen, done)| async move {
        if done {
            return None;
        }
        let (items, next) = match fetch(token).await {
            Ok(page) => page,
            Err(error) => return Some((vec![Err(error)], (fetch, None, seen, true))),
        };
        let mut batch: Vec<Result<T>> = items.into_iter().map(Ok).collect();
        let next = next.filter(|token| !token.is_empty());
        let repeated = next.as_ref().is_some_and(|token| !seen.insert(token.clone()));
        if repeated {
            batch.push(Err(Error::Pagination(
                "the server returned the same page token twice".into(),
            )));
        }
        let done = repeated || next.is_none();
        Some((batch, (fetch, next, seen, done)))
    })
    .map(stream::iter)
    .flatten()
    .boxed()
}

pub(crate) fn iterate_offset<'a, T, F, Fut>(fetch: F) -> BoxStream<'a, Result<T>>
where
    T: Send + 'a,
    F: Fn(i64) -> Fut + Send + 'a,
    Fut: Future<Output = Result<(Vec<T>, (Option<i64>, Option<i64>))>> + Send + 'a,
{
    stream::try_unfold((fetch, 0_i64, false), |(fetch, offset, done)| async move {
        if done {
            return Ok(None);
        }
        let (items, (received, total)) = fetch(offset).await?;
        if let Some(received) = received.filter(|value| !items.is_empty() && *value != offset) {
            return Err(Error::Pagination(format!(
                "asked for offset {offset} but received offset {received}"
            )));
        }
        let next = offset + i64::try_from(items.len()).unwrap_or(i64::MAX);
        let done = items.is_empty() || total.is_some_and(|total| next >= total);
        Ok(Some((stream::iter(items.into_iter().map(Ok)), (fetch, next, done))))
    })
    .try_flatten()
    .boxed()
}
