package processor_test

import (
	"testing"

	"github.com/databahn/interview/duplicate-work/internal/processor"
	"github.com/databahn/interview/duplicate-work/internal/queue"
	"github.com/databahn/interview/duplicate-work/internal/store"
	"github.com/databahn/interview/duplicate-work/internal/webhook"
)

func TestHappyPathSingleDelivery(t *testing.T) {
	hook := webhook.NewClient()
	records := store.NewProcessed()
	p := &processor.Processor{Hook: hook, Records: records}

	q := queue.New()
	q.Enqueue("job-1", "payload-a")
	q.Drain(p.Handle)

	if got := hook.DeliveryCount("job-1"); got != 1 {
		t.Fatalf("delivery count: got %d want 1", got)
	}
	if !records.IsProcessed("job-1") {
		t.Fatal("expected job marked processed")
	}
}

// TestRetryStormDoesNotDuplicateSideEffects — failing until candidate fixes ordering/idempotency.
func TestRetryStormDoesNotDuplicateSideEffects(t *testing.T) {
	hook := webhook.NewClient()
	records := store.NewProcessed()
	p := &processor.Processor{
		Hook:                 hook,
		Records:              records,
		PostSendFailuresLeft: 1,
	}

	q := queue.New()
	q.Enqueue("job-99", "charge")

	// First attempt: webhook succeeds, then handler returns error → retry enqueued.
	if !q.ProcessOne(p.Handle) {
		t.Fatal("expected one job")
	}
	// Second attempt: should NOT double-charge if idempotency is correct.
	q.Drain(p.Handle)

	if got := hook.DeliveryCount("job-99"); got != 1 {
		t.Fatalf("duplicate side effect: webhook called %d times, want 1", got)
	}
}