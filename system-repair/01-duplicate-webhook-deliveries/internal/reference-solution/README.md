# Reference solution (interviewers only)

## Fix

Record idempotency **before** side effect, or skip side effect when already processed **after** a partial failure.

Minimal change in `processor/processor.go`:

```go
func (p *Processor) Handle(job queue.Job) error {
	if p.Records.IsProcessed(job.ID) {
		return nil
	}

	// Reserve idempotency before irreversible webhook (at-least-once delivery).
	p.Records.Mark(job.ID)

	payload := fmt.Sprintf("job:%s:%s", job.ID, job.Payload)
	if err := p.Hook.Send(job.ID, payload); err != nil {
		return err
	}

	if p.PostSendFailuresLeft > 0 {
		p.PostSendFailuresLeft--
		return errors.New("simulated post-send failure (retry)")
	}

	return nil
}
```

Production follow-up: transactional outbox, or webhook idempotency keys + 409 handling.

Verify: `go test ./...`