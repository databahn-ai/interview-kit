package app

import (
	"context"
	"sync"
	"time"
)

type Worker struct {
	wg sync.WaitGroup
}

func (w *Worker) Start(ctx context.Context) {
	w.wg.Add(1)
	go func() {
		defer w.wg.Done()
		tick := time.NewTicker(2 * time.Millisecond)
		defer tick.Stop()
		for {
			select {
			case <-tick.C:
				// bug: never watches ctx.Done()
			}
		}
	}()
}