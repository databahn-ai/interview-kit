package app

import "time"

type Stock struct {
	onHand int
}

func (s *Stock) Buy(qty int) bool {
	if s.onHand < qty {
		return false
	}
	time.Sleep(50 * time.Microsecond) // widens lost-update window
	s.onHand -= qty                   // bug: no locking
	return true
}