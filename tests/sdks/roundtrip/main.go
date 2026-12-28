package main

import (
	"encoding/json"
	"log"
	"os"

	"github.com/guidoiaquinti/unifi-unofficial-sdk/sdks/go/torture"
)

type outcome struct {
	Kind string `json:"kind"`
	JSON any    `json:"json"`
}

func main() {
	var cases map[string]json.RawMessage
	if err := json.NewDecoder(os.Stdin).Decode(&cases); err != nil {
		log.Fatal(err)
	}
	result := map[string]outcome{}
	for name, raw := range cases {
		var page torture.RulePage
		if err := json.Unmarshal(raw, &page); err != nil {
			log.Fatalf("%s: %v", name, err)
		}
		kind := "Unknown"
		if page.Data[0].Ipv4Rule != nil {
			kind = "Ipv4Rule"
		} else if page.Data[0].MacRule != nil {
			kind = "MacRule"
		} else if page.Data[0].PlainRule != nil {
			kind = "PlainRule"
		}
		result[name] = outcome{kind, page}
	}
	built := torture.Ipv4Rule{ID: "1", ProtocolFilter: []string{"TCP"}}
	built.Extra.SetNull("note")
	result["built"] = outcome{"Ipv4Rule", built}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
