package app

import (
  "sync"
  "testing"
)

func TestConcurrentCheckoutNoOversell(t *testing.T) {
  st := &Stock{onHand: 1}
  var wg sync.WaitGroup
  wins := 0
  var mu sync.Mutex
  for i := 0; i < 10; i++ {
    wg.Add(1)
    go func() {
      defer wg.Done()
      if st.Buy(1) {
        mu.Lock()
        wins++
        mu.Unlock()
      }
    }()
  }
  wg.Wait()
  if wins != 1 {
    t.Fatalf("successful buys: got %d want 1", wins)
  }
}
