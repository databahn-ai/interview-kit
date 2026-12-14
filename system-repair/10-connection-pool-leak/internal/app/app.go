package app

type Pool struct {
  max int
  inUse int
}

func (p *Pool) Borrow() bool {
  if p.inUse >= p.max { return false }
  p.inUse++
  return true
}

func (p *Pool) Return() {
  // bug: forgot to decrement inUse
}
