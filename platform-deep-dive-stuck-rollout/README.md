# Incident: fleet rollout stuck at 60% — duplicate cloud actions

## Symptom

- Config rollout **v3** stuck: **6/10** agents on v3, **4/10** on v2.
- Cloud API **CreateResource** calls **doubled** for the same `asset_id` (finance alert).
- Half the fleet logs `skipped: config version mismatch`; the other half logs `applied v3`.

Pager started **14:02 UTC** after `fleet-controller` deploy `a1b9c2d` (see `CHANGELOG.md`).

## Your job

1. State **impact** and which subsystems you’ll inspect first.
2. **Localize** why v2 agents skip work and why duplicates occur.
3. **Fix** so mixed-version fleets don’t double-apply or permanently skip valid work.
4. `go test ./...` and `go test ./... -race` must pass.
5. Add or update tests for mixed v2/v3 fleet behavior if gaps remain.

AI allowed; share screen including AI.

## Setup

```bash
go test ./... -count=1
```

Failing tests:

- `TestMixedFleet_NoDuplicateApply`
- `TestMixedFleet_v2AgentEventuallyAppliesWhenCompatible`

## Layout

- `internal/config/` — versioned fleet config
- `internal/agent/` — agent apply loop
- `internal/cloud/` — idempotency-unsafe API stub
- `internal/fleet/` — coordinates agents (rollout)

## Out of scope

- Real Kubernetes; new databases; rewriting as a greenfield service

## Done when

All tests pass; you can give a 60-second postmortem.