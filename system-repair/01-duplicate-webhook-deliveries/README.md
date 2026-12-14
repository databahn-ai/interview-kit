# Incident: duplicate webhook deliveries

## Symptom

After enabling **automatic retries** on the work queue, customers report **duplicate webhook calls** for the same `job_id`. Finance sees double charges on ~3% of jobs. Error rate is normal.

Deploy note (Tuesday): retry middleware added in `processor.Process`.

## Your job

1. **Impact** — Who is affected? What breaks?
2. **Localize** — Find the bug in this repository.
3. **Fix** — Minimal change; retries must remain enabled.
4. **Prove** — `go test ./...` passes. Strengthen or add a test if needed.
5. **Postmortem** (tell interviewer) — Root cause, fix, one monitoring or process follow-up.

AI tools are allowed. Share your screen including any AI you use.

## Setup

```bash
go test ./... -count=1
```

`TestRetryStormDoesNotDuplicateSideEffects` is **failing** — that is the incident.

## Layout

- `internal/queue/` — in-memory queue with retry
- `internal/processor/` — handles a job (calls external webhook stub)
- `internal/webhook/` — records deliveries (test checks duplicates)

## Out of scope

- Replacing the queue with Kafka/RabbitMQ
- Rewriting the project layout
- Disabling retries entirely

## Done when

All tests pass and you can explain why duplicates happened.