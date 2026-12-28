// Package core holds the connection, error and JSON handling shared by every service.
package core

import (
	"bytes"
	"encoding/json"
	"reflect"
	"strings"
	"sync"
)

// Extra holds JSON fields that have no Go field, and explicit nulls.
type Extra map[string]json.RawMessage

// SetNull sends an explicit JSON null for a field, which is different from leaving it out.
func (e *Extra) SetNull(field string) {
	if *e == nil {
		*e = Extra{}
	}
	(*e)[field] = json.RawMessage("null")
}

// Ptr returns a pointer to v, for optional fields and parameters.
func Ptr[T any](v T) *T { return &v }

// Values drops null items from a list.
func Values[T any](items []*T) []T {
	result := make([]T, 0, len(items))
	for _, item := range items {
		if item != nil {
			result = append(result, *item)
		}
	}
	return result
}

var knownFields sync.Map

func fieldsOf(kind reflect.Type) map[string]bool {
	if cached, ok := knownFields.Load(kind); ok {
		return cached.(map[string]bool)
	}
	names := map[string]bool{}
	for i := range kind.NumField() {
		name, _, _ := strings.Cut(kind.Field(i).Tag.Get("json"), ",")
		if name != "" && name != "-" {
			names[name] = true
		}
	}
	knownFields.Store(kind, names)
	return names
}

// DecodeObject fills known fields and keeps everything else in extra.
func DecodeObject(data []byte, target any, extra *Extra) error {
	if err := json.Unmarshal(data, target); err != nil {
		return err
	}
	var all map[string]json.RawMessage
	if err := json.Unmarshal(data, &all); err != nil {
		return err
	}
	for name := range fieldsOf(reflect.TypeOf(target).Elem()) {
		if value, ok := all[name]; ok && !bytes.Equal(value, []byte("null")) {
			delete(all, name)
		}
	}
	*extra = nil
	if len(all) > 0 {
		*extra = all
	}
	return nil
}

// EncodeObject writes known fields and adds extra ones that are not already present.
func EncodeObject(source any, extra Extra) ([]byte, error) {
	data, err := json.Marshal(source)
	if err != nil || len(extra) == 0 {
		return data, err
	}
	all := map[string]json.RawMessage{}
	if err := json.Unmarshal(data, &all); err != nil {
		return nil, err
	}
	for name, value := range extra {
		if _, ok := all[name]; !ok {
			all[name] = value
		}
	}
	return json.Marshal(all)
}

// Tag reads the property that selects a union variant.
func Tag(data []byte, name string) string {
	var all map[string]json.RawMessage
	var value string
	if json.Unmarshal(data, &all) != nil || json.Unmarshal(all[name], &value) != nil {
		return ""
	}
	return value
}
