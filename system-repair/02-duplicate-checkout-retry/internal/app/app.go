package app

import "fmt"

type Order struct{ ID, Key string }

type Store struct{ orders []Order }

func (s *Store) Create(key string) Order {
	o := Order{ID: randomID(), Key: key}
	s.orders = append(s.orders, o)
	return o
}

func (s *Store) CountByKey(key string) int {
	n := 0
	for _, o := range s.orders {
		if o.Key == key {
			n++
		}
	}
	return n
}

type Checkout struct{ Store *Store }

func (c *Checkout) Post(key string) (Order, error) {
	o := c.Store.Create(key)
	if c.Store.CountByKey(key) > 1 {
		return Order{}, nil // bug: should check BEFORE create
	}
	return o, nil
}

var seq int

func randomID() string {
	seq++
	return fmt.Sprintf("ord-%d", seq)
}