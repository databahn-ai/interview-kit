package store

import "sync"

// Processed tracks job IDs that finished successfully.
type Processed struct {
	mu   sync.Mutex
	seen map[string]struct{}
}

func NewProcessed() *Processed {
	return &Processed{seen: make(map[string]struct{})}
}

func (p *Processed) Mark(jobID string) {
	p.mu.Lock()
	defer p.mu.Unlock()
	p.seen[jobID] = struct{}{}
}

func (p *Processed) IsProcessed(jobID string) bool {
	p.mu.Lock()
	defer p.mu.Unlock()
	_, ok := p.seen[jobID]
	return ok
}