package app

import (
	"sync"
	"testing"
	"time"
)

func TestTransferNoDeadlock(t *testing.T) {
	for attempt := 0; attempt < 50; attempt++ {
		a := &Wallet{id: 1}
		b := &Wallet{id: 2}
		var wg sync.WaitGroup
		wg.Add(2)
		go func() {
			defer wg.Done()
			Transfer(a, b, 1)
		}()
		go func() {
			defer wg.Done()
			AdminRebalance(a, b)
		}()
		done := make(chan struct{})
		go func() {
			wg.Wait()
			close(done)
		}()
		select {
		case <-done:
		case <-time.After(200 * time.Millisecond):
			t.Fatal("deadlock suspected on transfer vs admin rebalance")
		}
	}
}