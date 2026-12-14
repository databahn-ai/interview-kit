package app

import (
	"sync"
	"testing"
	"time"
)

func TestReloadKeepsInvariant(t *testing.T) {
	var wg sync.WaitGroup
	for i := 0; i < 500; i++ {
		wg.Add(1)
		go func(n int) {
			defer wg.Done()
			Reload(n, 1000-n)
		}(i)
	}
	wg.Wait()
	time.Sleep(5 * time.Millisecond)
	if !Valid() {
		t.Fatalf("corrupt config payload %q", Payload)
	}
}