# System repair — 25 debug exercises

Each folder is a **small Go service** (or multi-package app) with a **real defect**. Candidates run `go test ./...`; failing tests are the incident. Fix minimally until green.

**Verify starters (CI):** `./verify-starters.sh` — expects every exercise to fail tests before the fix.

**Candidate zip:** zip one folder, exclude `INTERVIEWER.md`:

```bash
cd system-repair/01-duplicate-webhook-deliveries
zip -r ../../candidate-sr-01.zip . -x INTERVIEWER.md
```

| # | Folder | Failing test (starter) | Theme |
|---|--------|------------------------|--------|
| 01 | `01-duplicate-webhook-deliveries/` | `TestRetryStormDoesNotDuplicateSideEffects` | Idempotency / retries |
| 02 | `02-duplicate-checkout-retry/` | `TestIdempotentCheckoutRetry` | Idempotency key |
| 03 | `03-outbox-duplicate-publish/` | `TestOutboxPublishesOnce` | Outbox duplicate |
| 04 | `04-saga-missing-compensation/` | `TestSagaReleasesInventoryOnPaymentFail` | Saga compensate |
| 05 | `05-consumer-double-apply/` | `TestConsumerAtLeastOnceIdempotent` | Consumer dedupe |
| 06 | `06-stuck-config-rollout/` | `TestMixedFleet_*` | Rollout / fleet |
| 07 | `07-feature-flag-regional-default/` | `TestRegionalFlagOverride` | Feature flags |
| 08 | `08-config-unsafe-reload/` | `TestReloadKeepsInvariant` (`-race`) | Config concurrency |
| 09 | `09-kill-switch-bypass/` | `TestKillSwitchBlocksWrites` | Kill switch |
| 10 | `10-connection-pool-leak/` | `TestPoolReturnsConnection` | Pool leak |
| 11 | `11-context-goroutine-leak/` | `TestWorkerRespectsCancel` | Context / goroutines |
| 12 | `12-unbounded-queue-no-backpressure/` | `TestQueueRejectsWhenFull` | Backpressure |
| 13 | `13-retry-storm-no-cap/` | `TestRetryBudgetExhausted` | Retry budget |
| 14 | `14-inventory-lost-update/` | `TestConcurrentCheckoutNoOversell` | Lost update |
| 15 | `15-wallet-deadlock-ordering/` | `TestTransferNoDeadlock` | Deadlock order |
| 16 | `16-permission-cache-stale/` | `TestRevokeImmediateDeny` | Cache invalidation |
| 17 | `17-projector-out-of-order/` | `TestProjectorIgnoresStaleVersion` | Event ordering |
| 18 | `18-tenant-list-leak/` | `TestListInvoicesTenantScoped` | Multi-tenant |
| 19 | `19-admin-route-missing-authz/` | `TestAdminRefundForbiddenForUser` | Authz |
| 20 | `20-webhook-signature-body-mismatch/` | `TestWebhookRejectsWrongSignature` | Webhook HMAC |
| 21 | `21-service-token-too-broad/` | `TestWriteRequiresWriteScope` | Service scope |
| 22 | `22-missing-correlation-id/` | `TestPropagatesRequestID` | Correlation ID |
| 23 | `23-misleading-retry-config/` | `TestBackoffIncreases` | Retry backoff |
| 24 | `24-extract-notification-boundary/` | `TestPlatformWiresNotifier` | Architecture / boundary |
| 25 | `25-dual-write-search-drift/` | `TestSearchIndexUpdatedWithSQL` | Dual write |

**Legacy paths:** `platform-screening-duplicate-work/` and `platform-deep-dive-stuck-rollout/` are copies of **01** and **06**.

**Regenerate 02–05, 07–25:** `python3 generate_exercises.py` (then re-apply manual fixes for 08, 11, 14, 15 if needed).