package store

import "sync"

type Applied struct {
	mu   sync.Mutex
	seen map[string]struct{}
}

func NewApplied() *Applied {
	return &Applied{seen: make(map[string]struct{})}
}

func (a *Applied) Mark(assetID string) {
	a.mu.Lock()
	defer a.mu.Unlock()
	a.seen[assetID] = struct{}{}
}

func (a *Applied) Has(assetID string) bool {
	a.mu.Lock()
	defer a.mu.Unlock()
	_, ok := a.seen[assetID]
	return ok
}