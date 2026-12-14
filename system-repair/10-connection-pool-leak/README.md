# Incident: database connection pool exhausted

## Symptom

After cache-warming deploy, **write latency** spikes; pool shows max connections.

## Your job

1. **Impact** — Who is affected?
2. **Localize** — Find the bug in this repository.
3. **Fix** — Minimal change.
4. **Prove** — `go test ./... -count=1` passes.
5. **Postmortem** (oral) — Root cause and one monitor.

AI tools allowed. Share screen including any AI.

## Setup

```bash
go test ./... -count=1
```

**`TestPoolReturnsConnection`** is failing — that is the incident.

## Out of scope

- Rewriting the whole service layout
- Disabling the feature entirely (unless ticket allows)
