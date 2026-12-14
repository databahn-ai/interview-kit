package processor

import (
	"errors"
	"fmt"

	"github.com/databahn/interview/duplicate-work/internal/queue"
	"github.com/databahn/interview/duplicate-work/internal/store"
	"github.com/databahn/interview/duplicate-work/internal/webhook"
)

// Processor runs jobs from the queue.
type Processor struct {
	Hook    *webhook.Client
	Records *store.Processed
	// PostSendFailuresLeft simulates crash/503 after webhook OK but before finish (tests).
	// Each failed attempt decrements until zero, then the handler completes.
	PostSendFailuresLeft int
}

func (p *Processor) Handle(job queue.Job) error {
	if p.Records.IsProcessed(job.ID) {
		return nil
	}

	payload := fmt.Sprintf("job:%s:%s", job.ID, job.Payload)
	if err := p.Hook.Send(job.ID, payload); err != nil {
		return err
	}

	if p.PostSendFailuresLeft > 0 {
		p.PostSendFailuresLeft--
		return errors.New("simulated post-send failure (retry)")
	}

	p.Records.Mark(job.ID)
	return nil
}