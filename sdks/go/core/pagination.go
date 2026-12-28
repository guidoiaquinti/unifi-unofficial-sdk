package core

import (
	"fmt"
	"iter"
)

// Position describes where an offset page sits in the full result.
type Position struct{ Offset, Total *int64 }

// IterateToken follows page tokens until the server stops sending one.
func IterateToken[T any](fetch func(token *string) ([]T, *string, error)) iter.Seq2[T, error] {
	return func(yield func(T, error) bool) {
		var zero T
		var token *string
		seen := map[string]bool{}
		for {
			items, next, err := fetch(token)
			if err != nil {
				yield(zero, err)
				return
			}
			for _, item := range items {
				if !yield(item, nil) {
					return
				}
			}
			if next == nil || *next == "" {
				return
			}
			if seen[*next] {
				yield(zero, fmt.Errorf("%w: the server returned the same page token twice", ErrPagination))
				return
			}
			seen[*next] = true
			token = next
		}
	}
}

// IterateOffset advances by the number of items received until the total is reached.
func IterateOffset[T any](fetch func(offset *int64) ([]T, Position, error)) iter.Seq2[T, error] {
	return func(yield func(T, error) bool) {
		var zero T
		var offset int64
		for {
			requested := offset
			items, position, err := fetch(&requested)
			if err != nil {
				yield(zero, err)
				return
			}
			if len(items) > 0 && position.Offset != nil && *position.Offset != offset {
				yield(zero, fmt.Errorf("%w: asked for offset %d but received offset %d", ErrPagination, offset, *position.Offset))
				return
			}
			for _, item := range items {
				if !yield(item, nil) {
					return
				}
			}
			offset += int64(len(items))
			if len(items) == 0 || (position.Total != nil && offset >= *position.Total) {
				return
			}
		}
	}
}
