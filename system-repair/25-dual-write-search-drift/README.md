# Incident: search index diverges from SQL

## Symptom

UI search shows **stale titles** after SQL update; dual-write to index fails silently.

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

**`TestSearchIndexUpdatedWithSQL`** is failing — that is the incident.

## Out of scope

- Rewriting the whole service layout
- Disabling the feature entirely (unless ticket allows)
