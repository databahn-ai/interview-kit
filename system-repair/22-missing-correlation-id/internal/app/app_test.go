package app

import (
  "testing"
)

func TestPropagatesRequestID(t *testing.T) {
  c := &Client{}
  c.Call(Request{ID: "req-42"})
  if c.LastID != "req-42" {
    t.Fatalf("last id: got %q want req-42", c.LastID)
  }
}
