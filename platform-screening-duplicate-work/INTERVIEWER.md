# Interviewer — screening: duplicate work

## Root cause

`processor.Process` performs the **side effect (webhook send) before** recording idempotency in `store.Processed`. On retry after failure **after** webhook succeeded but **before** mark-processed, the job runs the webhook again.

Correct fix examples:

- Mark processed **before** side effect (with careful failure handling), or
- Idempotency key on webhook / check `store.IsProcessed` **before** side effect, or
- Store "delivery attempted" in same transactional step as business rules allow

**Accept:** any fix that makes `TestRetryStormDoesNotDuplicateSideEffects` pass without disabling retries.

## Red herring

CHANGELOG mentions retries — real bug is ordering/idempotency, not retry count.

## Perturbation (~minute 40)

> “A customer says duplicates only happen on **HTTP 503 from webhook**—not on worker crashes. Does your fix cover that? Show me in tests or code.”

Expected: they tie retry-on-503 to re-execution path without idempotency.

## Level bar

| | Mid | Senior |
|---|-----|--------|
| 3 | Finds ordering bug, fix, tests green | Same + names at-least-once semantics |
| 4 | Minimal fix + adds clear regression test | + discusses idempotency keys in prod, metrics (`webhook_duplicate_total`) |

## Do not

- Point at `processor.go` line without their investigation
- Accept “disable retries” as only fix

## AI traps

Models often suggest distributed locks or new infra—redirect to minimal in-repo fix.