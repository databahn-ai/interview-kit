package app

import (
	"sync"
	"time"
)

type Wallet struct {
	mu  sync.Mutex
	id  int
	bal int
}

func Transfer(a, b *Wallet, amount int) {
	a.mu.Lock()
	time.Sleep(20 * time.Millisecond)
	b.mu.Lock()
	a.bal -= amount
	b.bal += amount
	b.mu.Unlock()
	a.mu.Unlock()
}

func AdminRebalance(a, b *Wallet) {
	b.mu.Lock()
	a.mu.Lock()
	b.mu.Unlock()
	a.mu.Unlock()
}