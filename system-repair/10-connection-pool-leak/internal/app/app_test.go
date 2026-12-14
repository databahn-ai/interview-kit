package app

import (
  "testing"
)

func TestPoolReturnsConnection(t *testing.T) {
  p := &Pool{max: 2}
  if !p.Borrow() || !p.Borrow() { t.Fatal("expected two borrows") }
  if p.Borrow() { t.Fatal("pool should be full") }
  p.Return()
  if !p.Borrow() { t.Fatal("expected borrow after return") }
}
