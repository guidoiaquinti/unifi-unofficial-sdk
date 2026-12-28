package core

import (
	"errors"
	"fmt"
	"time"
)

// Compare with errors.Is to decide how to react to a failure.
var (
	ErrConfiguration  = errors.New("unifi: invalid configuration")
	ErrAuthentication = errors.New("unifi: authentication failed")
	ErrPermission     = errors.New("unifi: permission denied")
	ErrNotFound       = errors.New("unifi: not found")
	ErrRateLimit      = errors.New("unifi: rate limited")
	ErrServer         = errors.New("unifi: server error")
	ErrTimeout        = errors.New("unifi: request timed out")
	ErrTransport      = errors.New("unifi: no response")
	ErrDecode         = errors.New("unifi: invalid response")
	ErrPagination     = errors.New("unifi: pagination made no progress")
)

// APIError is an error response from the API.
type APIError struct {
	Status  int
	Message string
	Code    string
	TraceID string
	// RetryAfter is the delay the server asked for, or nil when it did not send one.
	RetryAfter *time.Duration
	Body       string
}

func (e *APIError) Error() string {
	if e.Code != "" {
		return fmt.Sprintf("HTTP %d: %s (code %s)", e.Status, e.Message, e.Code)
	}
	return fmt.Sprintf("HTTP %d: %s", e.Status, e.Message)
}

// Is matches the sentinel errors above.
func (e *APIError) Is(target error) bool {
	switch target {
	case ErrAuthentication:
		return e.Status == 401
	case ErrPermission:
		return e.Status == 403
	case ErrNotFound:
		return e.Status == 404
	case ErrRateLimit:
		return e.Status == 429
	case ErrServer:
		return e.Status >= 500
	}
	return false
}
