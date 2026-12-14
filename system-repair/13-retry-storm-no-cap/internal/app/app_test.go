package app

import (
  "testing"
)

func TestRetryBudgetExhausted(t *testing.T) {
  d := &Downstream{fail: true}
  done := make(chan struct{})
  go func() {
    _ = CallWithRetry(d)
    close(done)
  }()
  select {
  case <-done:
  default:
    t.Fatal("retry loop should stop with budget")
  }
}
