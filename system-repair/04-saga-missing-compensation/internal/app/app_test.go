package app

import (
  "testing"
)

func TestSagaReleasesInventoryOnPaymentFail(t *testing.T) {
  inv := NewInventory()
  pay := &Payment{fail: true}
  _ = PlaceOrder(inv, pay, "sku-1")
  if inv.Reserved("sku-1") != 0 {
    t.Fatalf("reserved: got %d want 0", inv.Reserved("sku-1"))
  }
}
