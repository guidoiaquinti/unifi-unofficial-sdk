// Command surface prints the exported API of a Go module as JSON: {symbol: [signature, breaks when added]}.
// It uses only the standard library and only parses the module, so it never runs its code.
package main

import (
	"encoding/json"
	"fmt"
	"go/ast"
	"go/parser"
	"go/token"
	"go/types"
	"io/fs"
	"os"
	"path/filepath"
	"strings"
)

type symbol [2]any

func main() {
	root := os.Args[1]
	found := map[string]symbol{}
	err := filepath.WalkDir(root, func(path string, entry fs.DirEntry, err error) error {
		if err != nil {
			return err
		}
		if entry.IsDir() && (entry.Name() == "internal" || entry.Name() == "testdata") {
			return filepath.SkipDir
		}
		if entry.IsDir() || !strings.HasSuffix(path, ".go") || strings.HasSuffix(path, "_test.go") {
			return nil
		}
		file, err := parser.ParseFile(token.NewFileSet(), path, nil, parser.SkipObjectResolution)
		if err != nil {
			return err
		}
		directory, err := filepath.Rel(root, filepath.Dir(path))
		if err == nil {
			collect(filepath.ToSlash(directory), file, found)
		}
		return err
	})
	if err == nil {
		err = json.NewEncoder(os.Stdout).Encode(found)
	}
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}

func collect(pkg string, file *ast.File, found map[string]symbol) {
	for _, declaration := range file.Decls {
		switch d := declaration.(type) {
		case *ast.FuncDecl:
			if !d.Name.IsExported() {
				continue
			}
			name := d.Name.Name
			if d.Recv != nil {
				receiver := strings.TrimPrefix(types.ExprString(d.Recv.List[0].Type), "*")
				receiver, _, _ = strings.Cut(receiver, "[")
				if !ast.IsExported(receiver) {
					continue
				}
				name = receiver + "." + name
			}
			found[pkg+"."+name] = symbol{signature(d.Type), false}
		case *ast.GenDecl:
			for _, spec := range d.Specs {
				switch s := spec.(type) {
				case *ast.TypeSpec:
					if s.Name.IsExported() {
						typeSpec(pkg+"."+s.Name.Name, s, found)
					}
				case *ast.ValueSpec:
					for _, name := range s.Names {
						if name.IsExported() {
							text := d.Tok.String()
							if s.Type != nil {
								text += " " + types.ExprString(s.Type)
							}
							found[pkg+"."+name.Name] = symbol{text, false}
						}
					}
				}
			}
		}
	}
}

func typeSpec(name string, spec *ast.TypeSpec, found map[string]symbol) {
	prefix := "type"
	if spec.Assign.IsValid() {
		prefix = "alias"
	}
	prefix += fields(spec.TypeParams)
	switch t := spec.Type.(type) {
	case *ast.StructType:
		found[name] = symbol{prefix + " struct", false}
		for _, field := range t.Fields.List {
			text := types.ExprString(field.Type)
			if field.Names == nil {
				found[name+"."+text] = symbol{"embedded", false}
			}
			for _, fieldName := range field.Names {
				if fieldName.IsExported() {
					found[name+"."+fieldName.Name] = symbol{text, false}
				}
			}
		}
	case *ast.InterfaceType:
		found[name] = symbol{prefix + " interface", false}
		for _, method := range t.Methods.List {
			text := types.ExprString(method.Type)
			if function, ok := method.Type.(*ast.FuncType); ok {
				text = signature(function)
			}
			label := text
			if method.Names != nil {
				label = method.Names[0].Name
			}
			found[name+"."+label] = symbol{text, true}
		}
	default:
		found[name] = symbol{prefix + " " + types.ExprString(t), false}
	}
}

// signature leaves out parameter names, which callers never use.
func signature(function *ast.FuncType) string {
	return "func" + fields(function.TypeParams) + fields(function.Params) + " " + fields(function.Results)
}

func fields(list *ast.FieldList) string {
	if list == nil {
		return ""
	}
	var parts []string
	for _, field := range list.List {
		for range max(1, len(field.Names)) {
			parts = append(parts, types.ExprString(field.Type))
		}
	}
	return "(" + strings.Join(parts, ", ") + ")"
}
