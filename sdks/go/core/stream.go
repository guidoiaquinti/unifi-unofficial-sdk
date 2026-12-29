package core

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"iter"
	"net/http"
	"strings"
	"time"

	"github.com/coder/websocket"
)

const maxMessage = 16 << 20

// Stream yields events until ctx ends or the caller stops. A lost connection is opened again, up to
// the retry limit in a row. Events sent while it was down are lost.
func Stream[T any](ctx context.Context, t *Transport, r *Request) iter.Seq2[T, error] {
	return func(yield func(T, error) bool) {
		var zero T
		if !t.streams {
			yield(zero, fmt.Errorf("%w: event streams need a local connection; the cloud connector is not documented for them", ErrConfiguration))
			return
		}
		for failures := 0; ; failures++ {
			err := receive(ctx, t, r, func(data []byte) (bool, error) {
				failures = 0
				var event T
				if err := json.Unmarshal(data, &event); err != nil {
					return false, fmt.Errorf("%w: event: %w", ErrDecode, err)
				}
				return yield(event, nil), nil
			})
			var api *APIError
			permanent := errors.Is(err, ErrDecode) || (errors.As(err, &api) && !temporary(api.Status))
			if err == nil || ctx.Err() != nil {
				return
			}
			if permanent || failures >= t.retry.MaxRetries {
				yield(zero, err)
				return
			}
			select {
			case <-ctx.Done():
				return
			case <-time.After(t.retry.delay(failures)):
			}
		}
	}
}

// receive opens one connection. It returns nil only when the caller stopped.
func receive(ctx context.Context, t *Transport, r *Request, handle func([]byte) (bool, error)) error {
	address := "ws" + strings.TrimPrefix(t.base, "http") + r.path.String()
	if len(r.query) > 0 {
		address += "?" + r.query.Encode()
	}
	// The timeout covers only the handshake. It is cancelled once the connection is open.
	opening, cancel := context.WithCancel(ctx)
	defer cancel()
	timer := time.AfterFunc(t.timeout, cancel)
	client := *t.client
	client.Timeout = 0
	socket, response, err := websocket.Dial(opening, address, &websocket.DialOptions{
		HTTPClient: &client,
		HTTPHeader: http.Header{"X-Api-Key": {t.key()}, "User-Agent": {"unifi-unofficial-sdk-go/" + Version}},
	})
	if err != nil {
		if !timer.Stop() && ctx.Err() == nil {
			return fmt.Errorf("%w: the event stream did not open within %s", ErrTimeout, t.timeout)
		}
		if response != nil && response.StatusCode != http.StatusSwitchingProtocols {
			content, _ := io.ReadAll(io.LimitReader(response.Body, 4096))
			return apiError(response, content, t.key())
		}
		return fmt.Errorf("%w: the event stream did not open: %w", ErrTransport, cause(err))
	}
	defer socket.CloseNow()
	if !timer.Stop() {
		return fmt.Errorf("%w: the event stream did not open within %s", ErrTimeout, t.timeout)
	}
	socket.SetReadLimit(maxMessage)
	for {
		_, data, err := socket.Read(ctx)
		if err != nil {
			var closed websocket.CloseError
			if errors.As(err, &closed) {
				closed.Reason = hideKey(closed.Reason, t.key())
				err = closed
			}
			return fmt.Errorf("%w: the event stream was interrupted: %w", ErrTransport, err)
		}
		if more, err := handle(data); err != nil || !more {
			return err
		}
	}
}
