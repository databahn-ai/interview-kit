# System repair exercises (large codebases only)

No single-file `app.go` stubs. Use these **multi-package Go services** or the **Cappy Marketplace** app in [interview-terminal](https://github.com/databahn-ai/interview-terminal).

| Folder | Shape | Primary failing test |
|--------|--------|----------------------|
| `01-duplicate-webhook-deliveries/` | queue, processor, store, webhook | `TestRetryStormDoesNotDuplicateSideEffects` |
| `02-duplicate-checkout-retry/` | store, checkout, httpapi | `TestIdempotentCheckoutRetry` |
| `06-stuck-config-rollout/` | agent fleet + cloud stub | `TestMixedFleet_*` |

**Marketplace (Python):** clone `interview-terminal`, work under `marketplace/` — ten incidents on the practice site under **System repair → Marketplace** (same stories as Nightmare Mode, full app + pytest).

**Verify starters:** `./verify-starters.sh` — each exercise above must **fail** `go test ./...` until fixed.

**Candidate zip:**

```bash
cd system-repair/01-duplicate-webhook-deliveries
zip -r ../../candidate-sr-01.zip . -x INTERVIEWER.md
```

**Legacy aliases:** `platform-screening-duplicate-work/` = **01**; `platform-deep-dive-stuck-rollout/` = **06**.

**Algorithm / data-structure implementation** (Bloom filter, LRU, etc.) belongs on the [interview-terminal](https://github.com/databahn-ai/interview-terminal) **Round 1** track, not here. See `BACKLOG-IMPLEMENTATION.md` for problems to add next.