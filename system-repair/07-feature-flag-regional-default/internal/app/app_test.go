package app

import (
  "testing"
)

func TestRegionalFlagOverride(t *testing.T) {
  f := &Flags{global: "standard", regional: map[string]string{"eu-west": "eu-vat"}}
  if got := f.Price("eu-west"); got != "eu-vat" {
    t.Fatalf("price: got %q want eu-vat", got)
  }
}
