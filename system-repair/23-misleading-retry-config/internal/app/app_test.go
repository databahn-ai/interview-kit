package app

import (
  "testing"
)

func TestBackoffIncreases(t *testing.T) {
  r := &Retry{}
  Run(r, 3)
  if len(r.waits) < 3 || r.waits[2] <= r.waits[0] {
    t.Fatalf("expected increasing backoff, got %v", r.waits)
  }
}
