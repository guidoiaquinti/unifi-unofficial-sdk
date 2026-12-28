package main

import (
	"context"
	"encoding/json"
	"errors"
	"iter"
	"log"
	"os"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/core"
)

const consoleID = "AB12:34"

type testCase struct {
	Service, Operation, Mode, Key string
	Args                          map[string]json.RawMessage
}

func arg[T any](c testCase, name string) T {
	var value T
	if err := json.Unmarshal(c.Args[name], &value); err != nil {
		log.Fatalf("%s %s: %v", c.Operation, name, err)
	}
	return value
}

func upload() *core.Upload {
	return &core.Upload{Content: []byte("file data"), Filename: `a "b".png`, ContentType: "image/png"}
}

func first[T any](events iter.Seq2[T, error]) (any, error) {
	for event, err := range events {
		return event, err
	}
	return nil, errors.New("the stream ended without an event")
}

func collect[T any](items iter.Seq2[T, error]) (any, error) {
	result := []T{}
	for item, err := range items {
		if err != nil {
			return nil, err
		}
		result = append(result, item)
	}
	return result, nil
}

func main() {
	var task struct {
		URL   string
		Cases []testCase
	}
	if err := json.NewDecoder(os.Stdin).Decode(&task); err != nil {
		log.Fatal(err)
	}
	results := []map[string]any{}
	for _, c := range task.Cases {
		value, err := run(context.Background(), task.URL, c)
		if err != nil {
			results = append(results, map[string]any{"error": err.Error()})
			continue
		}
		if file, ok := value.(*core.Download); ok {
			value = map[string]any{"length": len(file.Content), "contentType": file.ContentType}
		}
		results = append(results, map[string]any{"value": value})
	}
	if err := json.NewEncoder(os.Stdout).Encode(results); err != nil {
		log.Fatal(err)
	}
}
