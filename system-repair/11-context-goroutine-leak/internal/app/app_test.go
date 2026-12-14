package app

import (
  "context"
  "testing"
  "time"
)

func TestWorkerRespectsCancel(t *testing.T) {
  ctx, cancel := context.WithCancel(context.Background())
  cancel()
  w := &Worker{}
  w.Start(ctx)
  done := make(chan struct{})
  go func() { w.wg.Wait(); close(done) }()
  select {
  case <-done:
  case <-time.After(200 * time.Millisecond):
    t.Fatal("worker did not exit promptly after cancel")
  }
}
