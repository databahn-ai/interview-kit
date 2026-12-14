package checkout

import (
	"errors"

	"github.com/databahn/interview/sr02/internal/store"
)

type Service struct {
	Orders *store.Orders
}

func (s *Service) Checkout(idempotencyKey string) (store.Order, error) {
	if idempotencyKey == "" {
		return store.Order{}, errors.New("missing idempotency key")
	}
	o := s.Orders.Create(idempotencyKey)
	if s.Orders.CountByKey(idempotencyKey) > 1 {
		return store.Order{}, nil
	}
	return o, nil
}