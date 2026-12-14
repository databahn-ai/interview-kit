package httpapi

import (
	"testing"

	"github.com/databahn/interview/sr02/internal/checkout"
	"github.com/databahn/interview/sr02/internal/store"
)

func TestIdempotentCheckoutRetry(t *testing.T) {
	orders := &store.Orders{}
	h := &Handler{Checkout: &checkout.Service{Orders: orders}}
	const key = "mobile-abc"
	if err := h.POST(key); err != nil {
		t.Fatal(err)
	}
	if err := h.POST(key); err != nil {
		t.Fatal(err)
	}
	if got := orders.CountByKey(key); got != 1 {
		t.Fatalf("orders for key: got %d want 1", got)
	}
}