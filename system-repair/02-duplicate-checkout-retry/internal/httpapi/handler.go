package httpapi

import (
	"github.com/databahn/interview/sr02/internal/checkout"
)

// Handler is the HTTP boundary for mobile checkout retries.
type Handler struct {
	Checkout *checkout.Service
}

func (h *Handler) POST(key string) error {
	_, err := h.Checkout.Checkout(key)
	return err
}