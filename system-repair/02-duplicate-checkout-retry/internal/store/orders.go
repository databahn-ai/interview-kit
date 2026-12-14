package store

import "fmt"

type Order struct {
	ID  string
	Key string
}

type Orders struct {
	orders []Order
}

func (s *Orders) Create(key string) Order {
	o := Order{ID: nextID(), Key: key}
	s.orders = append(s.orders, o)
	return o
}

func (s *Orders) CountByKey(key string) int {
	n := 0
	for _, o := range s.orders {
		if o.Key == key {
			n++
		}
	}
	return n
}

var seq int

func nextID() string {
	seq++
	return fmt.Sprintf("ord-%d", seq)
}