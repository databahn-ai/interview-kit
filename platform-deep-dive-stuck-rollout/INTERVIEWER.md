# Interviewer — deep dive: stuck rollout

## Root causes (two bugs)

### 1) Duplicate apply (`internal/agent/agent.go`)

Agent calls `cloud.CreateResource` **before** persisting apply state. Crash or retry → second Create for same `asset_id`.

**Fix pattern:** persist "apply started" / use idempotent Create keyed by asset, or check `store.Applied` before cloud call.

### 2) Version gate too strict (`internal/agent/agent.go`)

```go
if job.ConfigVersion != a.CurrentVersion {
    return nil // skip
}
```

During rollout, controller assigns v3 jobs while some agents still on v2 → **silent skip** with no requeue for compatible work.

**Fix patterns:**

- Controller only schedules to agents at matching version, or
- Agent accepts `job.ConfigVersion <= Target` with migration rules, or
- Jobs carry min supported version; v2 agent applies v2-compatible slice

Tests encode intended product rule:

- **No duplicate** cloud creates for same asset on retry
- **v2 agent** still applies jobs tagged `CompatibleWithV2: true` during mixed fleet

## Perturbation (~minute 55)

> “Customer revoked API key—cloud returns 401. Agents spin at 100% CPU. Add safe behavior: don’t retry forever; surface error. Keep your rollout fix.”

`internal/cloud` has `Revoked bool`—they should handle 401 without tight loop (agent backoff or mark failed).

Optional: expose via new test `TestCloudUnauthorized_NoHotLoop` (not required for pass if they discuss + small guard).

## Level bar

| | Senior | Staff |
|---|--------|-------|
| 3 | Both bugs fixed, tests green | |
| 4 | Clear idempotency story + rollout safety | + proposes controller/agent contract change doc |

## Log snippet (paste if candidate is stuck at minute 25)

```text
agent=7 version=2 msg="skipped: config version mismatch" job_cfg=3
agent=3 version=3 msg="applied v3" asset_id=aa-11
agent=3 version=3 msg="applied v3" asset_id=aa-11
```