package app

import (
  "testing"
)

func TestConsumerAtLeastOnceIdempotent(t *testing.T) {
  h := NewHandler()
  off := &Offset{}
  Process(off, h, "m-1")
  Process(off, h, "m-1") // redelivery
  if h.seen["m-1"] != 1 {
    t.Fatalf("apply count: got %d want 1", h.seen["m-1"])
  }
}
