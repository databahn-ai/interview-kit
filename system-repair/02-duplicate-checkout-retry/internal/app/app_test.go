package app

import (
  "testing"
)

func TestIdempotentCheckoutRetry(t *testing.T) {
  st := &Store{}
  c := &Checkout{Store: st}
  if _, err := c.Post("mobile-abc"); err != nil { t.Fatal(err) }
  if _, err := c.Post("mobile-abc"); err != nil { t.Fatal(err) }
  if got := st.CountByKey("mobile-abc"); got != 1 {
    t.Fatalf("orders for key: got %d want 1", got)
  }
}
