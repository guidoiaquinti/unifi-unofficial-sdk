package core

import (
	"bytes"
	"cmp"
	"context"
	"crypto/tls"
	"crypto/x509"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"math/rand/v2"
	"mime"
	"mime/multipart"
	"net"
	"net/http"
	"net/textproto"
	"net/url"
	"reflect"
	"regexp"
	"strconv"
	"strings"
	"time"
)

// CloudURL is the address of the UniFi cloud API.
const CloudURL = "https://api.ui.com"

const maxRetryAfter = time.Minute

var consoleIDs = regexp.MustCompile(`^[A-Za-z0-9:_-]+$`)

// RetryPolicy controls how often reads are retried after transient failures. Writes are never retried.
type RetryPolicy struct {
	MaxRetries int
	BaseDelay  time.Duration // 500 ms if zero
	MaxDelay   time.Duration // 8 s if zero
}

// Download is a binary response.
type Download struct {
	Content     []byte
	ContentType string
}

// Upload is a file to send.
type Upload struct {
	Content     []byte
	Filename    string
	ContentType string
}

type settings struct {
	timeout time.Duration
	retry   RetryPolicy
	client  *http.Client
	roots   *x509.CertPool
	baseURL string
}

// Option changes how a client connects.
type Option func(*settings)

// WithTimeout limits each attempt. The default is 30 seconds.
func WithTimeout(timeout time.Duration) Option { return func(s *settings) { s.timeout = timeout } }

// WithRetry replaces the retry policy.
func WithRetry(policy RetryPolicy) Option { return func(s *settings) { s.retry = policy } }

// WithRootCAs trusts a private certificate authority, such as the one that signed a console's certificate.
func WithRootCAs(roots *x509.CertPool) Option { return func(s *settings) { s.roots = roots } }

// WithHTTPClient uses your own client. Redirects are still not followed.
func WithHTTPClient(client *http.Client) Option { return func(s *settings) { s.client = client } }

// WithCloudURL replaces the cloud address, for tests or a proxy. Local clients ignore it.
func WithCloudURL(address string) Option { return func(s *settings) { s.baseURL = address } }

// Transport sends requests for one service on one connection.
type Transport struct {
	base    string
	key     func() string // a function, so that printing a Transport cannot reveal the key
	timeout time.Duration
	retry   RetryPolicy
	client  *http.Client
	streams bool
}

// NewCloudTransport connects to a service that runs in the UniFi cloud.
func NewCloudTransport(apiKey string, options ...Option) (*Transport, error) {
	return newTransport("", "", apiKey, options)
}

// NewLocalTransport connects directly to a console. The prefix is the service's path on the console.
func NewLocalTransport(baseURL, prefix, apiKey string, options ...Option) (*Transport, error) {
	if baseURL == "" {
		return nil, fmt.Errorf("%w: the base URL is empty", ErrConfiguration)
	}
	transport, err := newTransport(baseURL, prefix, apiKey, options)
	if err == nil {
		transport.streams = true
	}
	return transport, err
}

// NewConsoleTransport connects to a console through the UniFi cloud.
func NewConsoleTransport(consoleID, prefix, apiKey string, options ...Option) (*Transport, error) {
	if !consoleIDs.MatchString(consoleID) {
		return nil, fmt.Errorf("%w: the console ID is empty or contains unexpected characters", ErrConfiguration)
	}
	return newTransport("", "/v1/connector/consoles/"+consoleID+prefix, apiKey, options)
}

func newTransport(origin, prefix, apiKey string, options []Option) (*Transport, error) {
	s := settings{
		timeout: 30 * time.Second,
		retry:   RetryPolicy{MaxRetries: 2},
		baseURL: CloudURL,
	}
	for _, option := range options {
		option(&s)
	}
	s.retry.BaseDelay = cmp.Or(s.retry.BaseDelay, 500*time.Millisecond)
	s.retry.MaxDelay = cmp.Or(s.retry.MaxDelay, 8*time.Second)
	if origin == "" {
		origin = s.baseURL
	}
	base, err := checkOrigin(origin)
	if err != nil {
		return nil, err
	}
	if apiKey == "" || strings.ContainsFunc(apiKey, func(r rune) bool { return r <= ' ' || r > '~' }) {
		return nil, fmt.Errorf("%w: the API key is empty or contains invalid characters", ErrConfiguration)
	}
	if s.client != nil && s.roots != nil {
		return nil, fmt.Errorf("%w: use either WithHTTPClient or WithRootCAs", ErrConfiguration)
	}
	client := http.Client{}
	if s.client != nil {
		client = *s.client
	} else {
		client.Transport = roundTripper(s.roots)
	}
	client.CheckRedirect = func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse }
	return &Transport{
		base:    base + prefix,
		key:     func() string { return apiKey },
		timeout: s.timeout,
		retry:   s.retry,
		client:  &client,
	}, nil
}

// roundTripper starts from the default transport. A program may have replaced that, for example to trace
// requests. The replacement is used as it is, unless other certificates must be trusted.
func roundTripper(roots *x509.CertPool) http.RoundTripper {
	transport, standard := http.DefaultTransport.(*http.Transport)
	if standard {
		transport = transport.Clone()
	} else if roots == nil {
		return http.DefaultTransport
	} else {
		transport = &http.Transport{
			Proxy:                 http.ProxyFromEnvironment,
			ForceAttemptHTTP2:     true,
			MaxIdleConns:          100,
			IdleConnTimeout:       90 * time.Second,
			TLSHandshakeTimeout:   10 * time.Second,
			ExpectContinueTimeout: time.Second,
		}
	}
	transport.TLSClientConfig = &tls.Config{RootCAs: roots, MinVersion: tls.VersionTLS12}
	return transport
}

func checkOrigin(address string) (string, error) {
	parsed, err := url.Parse(address)
	if err != nil || parsed.Host == "" {
		return "", fmt.Errorf("%w: the base URL is not valid", ErrConfiguration)
	}
	if parsed.User != nil || parsed.RawQuery != "" || parsed.Fragment != "" || (parsed.Path != "" && parsed.Path != "/") {
		return "", fmt.Errorf("%w: the base URL must contain only a scheme, host and optional port", ErrConfiguration)
	}
	host := parsed.Hostname()
	loopback := host == "localhost" || (net.ParseIP(host) != nil && net.ParseIP(host).IsLoopback())
	if parsed.Scheme != "https" && (parsed.Scheme != "http" || !loopback) {
		return "", fmt.Errorf("%w: the base URL must use https (http is allowed only for localhost)", ErrConfiguration)
	}
	return parsed.Scheme + "://" + parsed.Host, nil
}

// Request describes one call. Generated code fills it in.
type Request struct {
	Method string
	Body   any
	Binary bool

	path   strings.Builder
	query  url.Values
	header http.Header
	err    error
}

// Literal adds fixed path text.
func (r *Request) Literal(text string) { r.path.WriteString(text) }

// Segment adds one encoded path parameter. Values that would change the path are refused.
func (r *Request) Segment(value any) {
	text := fmt.Sprint(value)
	if text == "" || text == "." || text == ".." {
		r.err = fmt.Errorf("%w: invalid path parameter %q", ErrConfiguration, text)
		return
	}
	for _, b := range []byte(text) {
		if b >= 'a' && b <= 'z' || b >= 'A' && b <= 'Z' || b >= '0' && b <= '9' || strings.IndexByte("-._~:", b) >= 0 {
			r.path.WriteByte(b)
		} else {
			fmt.Fprintf(&r.path, "%%%02X", b)
		}
	}
}

// Query adds a query parameter. Nil values are left out and lists repeat the name.
func (r *Request) Query(name string, value any) {
	if r.query == nil {
		r.query = url.Values{}
	}
	each(value, func(text string) { r.query.Add(name, text) })
}

// Header adds a header parameter.
func (r *Request) Header(name string, value any) {
	if r.header == nil {
		r.header = http.Header{}
	}
	each(value, func(text string) { r.header.Add(name, text) })
}

func each(value any, add func(string)) {
	v := reflect.ValueOf(value)
	for v.Kind() == reflect.Pointer {
		if v.IsNil() {
			return
		}
		v = v.Elem()
	}
	if v.Kind() == reflect.Slice {
		for i := range v.Len() {
			each(v.Index(i).Interface(), add)
		}
		return
	}
	if v.IsValid() {
		add(fmt.Sprint(v.Interface()))
	}
}

// Do sends the request and decodes the response into result, which may be nil.
func (t *Transport) Do(ctx context.Context, r *Request, result any) error {
	if r.err != nil {
		return r.err
	}
	body, contentType, err := encodeBody(r.Body)
	if err != nil {
		return fmt.Errorf("%w: %w", ErrConfiguration, err)
	}
	retries := 0
	if r.Method == http.MethodGet || r.Method == http.MethodHead {
		retries = t.retry.MaxRetries
	}
	for attempt := 0; ; attempt++ {
		content, received, err := t.attempt(ctx, r, body, contentType)
		if err == nil {
			return decode(r, content, received, result)
		}
		delay := t.retry.delay(attempt)
		var failure *APIError
		if errors.As(err, &failure) {
			if !temporary(failure.Status) {
				return err
			}
			if failure.RetryAfter != nil {
				if *failure.RetryAfter > maxRetryAfter {
					return err
				}
				delay = max(delay, *failure.RetryAfter)
			}
		}
		if attempt >= retries || ctx.Err() != nil {
			return err
		}
		timer := time.NewTimer(delay)
		select {
		case <-ctx.Done():
			timer.Stop()
			return ctx.Err()
		case <-timer.C:
		}
	}
}

func (p RetryPolicy) delay(attempt int) time.Duration {
	limit := min(p.MaxDelay, p.BaseDelay<<min(attempt, 20))
	return time.Duration(rand.Float64() * float64(limit))
}

func temporary(status int) bool {
	switch status {
	case 408, 429, 502, 503, 504:
		return true
	}
	return false
}

func encodeBody(body any) ([]byte, string, error) {
	switch value := body.(type) {
	case nil:
		return nil, "", nil
	case []byte:
		return value, "application/octet-stream", nil
	case *Upload:
		if value == nil {
			return nil, "", nil
		}
		var buffer bytes.Buffer
		form := multipart.NewWriter(&buffer)
		header := textproto.MIMEHeader{}
		header.Set("Content-Disposition", multipart.FileContentDisposition("file", value.Filename))
		if _, _, err := mime.ParseMediaType(value.ContentType); err != nil || strings.ContainsAny(value.ContentType, "\r\n") {
			return nil, "", errors.New("the upload's content type is not valid")
		}
		header.Set("Content-Type", value.ContentType)
		part, err := form.CreatePart(header)
		if err != nil {
			return nil, "", err
		}
		if _, err := part.Write(value.Content); err != nil {
			return nil, "", err
		}
		if err := form.Close(); err != nil {
			return nil, "", err
		}
		return buffer.Bytes(), form.FormDataContentType(), nil
	}
	if value := reflect.ValueOf(body); value.Kind() == reflect.Pointer && value.IsNil() {
		return nil, "", nil
	}
	encoded, err := json.Marshal(body)
	return encoded, "application/json", err
}

func decode(r *Request, content []byte, contentType string, result any) error {
	if result == nil {
		return nil
	}
	if download, ok := result.(*Download); ok {
		*download = Download{content, contentType}
		return nil
	}
	if err := json.Unmarshal(content, result); err != nil {
		if strings.HasPrefix(contentType, "text/html") {
			err = errors.New("the response is a web page, which a console sends if the application is not installed")
		}
		return fmt.Errorf("%w: %s %s: %w", ErrDecode, r.Method, r.path.String(), err)
	}
	return nil
}

func (t *Transport) attempt(ctx context.Context, r *Request, body []byte, contentType string) ([]byte, string, error) {
	limited, cancel := context.WithTimeout(ctx, t.timeout)
	defer cancel()
	address := t.base + r.path.String()
	if len(r.query) > 0 {
		address += "?" + r.query.Encode()
	}
	var reader io.Reader
	if body != nil {
		reader = bytes.NewReader(body)
	}
	request, err := http.NewRequestWithContext(limited, r.Method, address, reader)
	if err != nil {
		return nil, "", fmt.Errorf("%w: %s %s", ErrConfiguration, r.Method, r.path.String())
	}
	for name, values := range r.header {
		request.Header[name] = values
	}
	request.Header.Set("Accept", "application/json")
	if r.Binary {
		request.Header.Set("Accept", "*/*")
	}
	if body != nil {
		request.Header.Set("Content-Type", contentType)
	}
	request.Header.Set("User-Agent", "unifi-unofficial-sdk-go/"+Version)
	request.Header.Set("X-API-Key", t.key())

	response, err := t.client.Do(request)
	if err != nil {
		return nil, "", t.failure(ctx, limited, r, err)
	}
	defer response.Body.Close()
	content, err := io.ReadAll(response.Body)
	if err != nil {
		return nil, "", t.failure(ctx, limited, r, err)
	}
	if response.StatusCode < 200 || response.StatusCode > 299 {
		return nil, "", apiError(response, content, t.key())
	}
	return content, response.Header.Get("Content-Type"), nil
}

func (t *Transport) failure(parent, limited context.Context, r *Request, err error) error {
	if parent.Err() != nil {
		return parent.Err()
	}
	if limited.Err() != nil {
		return fmt.Errorf("%w: %s %s: no response within %s", ErrTimeout, r.Method, r.path.String(), t.timeout)
	}
	return fmt.Errorf("%w: %s %s: %w", ErrTransport, r.Method, r.path.String(), cause(err))
}

// cause leaves out the address that net/http adds, because it contains the whole query.
func cause(err error) error {
	var wrapped *url.Error
	if errors.As(err, &wrapped) {
		return wrapped.Err
	}
	return err
}

// hideKey removes the API key from what the server said, because programs log errors. JSON can write each
// character in several ways.
func hideKey(text, key string) string {
	var pattern strings.Builder
	for _, char := range []byte(key) {
		fmt.Fprintf(&pattern, `(?:\\u00(?i:%02[1]x)|\\?\x%02[1]x)`, char)
	}
	return regexp.MustCompile(pattern.String()).ReplaceAllString(text, "***")
}

func apiError(response *http.Response, body []byte, key string) error {
	content := hideKey(string(body), key)
	var data map[string]any
	_ = json.Unmarshal([]byte(content), &data)
	text := func(names ...string) string {
		for _, name := range names {
			switch value := data[name].(type) {
			case float64:
				return strconv.FormatFloat(value, 'f', -1, 64)
			case string:
				if value != "" {
					return value
				}
			}
		}
		return ""
	}
	failure := &APIError{
		Status:     response.StatusCode,
		Message:    text("message", "error"),
		Code:       text("code", "name"),
		TraceID:    text("traceId", "requestId"),
		RetryAfter: retryAfter(response.Header.Get("Retry-After")),
		Body:       content[:min(len(content), 4096)],
	}
	if failure.Message == "" {
		failure.Message = http.StatusText(response.StatusCode)
	}
	return failure
}

func retryAfter(value string) *time.Duration {
	if seconds, err := strconv.ParseUint(strings.TrimSpace(value), 10, 31); err == nil {
		return Ptr(time.Duration(seconds) * time.Second)
	}
	if when, err := http.ParseTime(value); err == nil {
		return Ptr(max(0, time.Until(when)))
	}
	return nil
}
