package app

import (
  "testing"
)

func TestQueueRejectsWhenFull(t *testing.T) {
  q := &Queue{cap: 2}
  _ = q.Enqueue("a")
  _ = q.Enqueue("b")
  if err := q.Enqueue("c"); err == nil {
    t.Fatal("expected reject when full")
  }
}
