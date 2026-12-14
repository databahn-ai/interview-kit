# Concrete interview questions (copy-paste)

Use **Part A** as the problem you give the candidate. Use **Part B** live during the session. Use **Part C** at the end. Repo links are optional if you use the matching folders in this kit.

---

## Part A — Main questions (give to candidate)

### A1. Screening — duplicate webhook on retry (60 min)

**Repo (optional):** `platform-screening-duplicate-work/`

> After we enabled **automatic retries** on the job queue, customers report **duplicate webhook calls** for the same `job_id`. About 3% of jobs double-charge. Queue error rate looks normal.
>
> **Questions for you to answer in this session:**
> 1. What is the **business impact**? Who is affected?
> 2. **Where in this codebase** does the duplicate happen? Walk us through the path.
> 3. **Fix it** with a minimal change. Retries must stay on.
> 4. Make **`go test ./...` pass**. If you add a test, explain what it guards.
> 5. In one minute: **root cause**, **fix**, and **one thing you’d monitor** in production.

---

### A2. Deep dive — rollout stuck at 60%, duplicate cloud creates (90 min)

**Repo (optional):** `platform-deep-dive-stuck-rollout/`

> Config rollout **v3** is stuck: **6 of 10** agents on v3, **4 on v2**. Cloud billing shows **duplicate `CreateResource`** for the same `asset_id`. Logs show half the fleet **skipping** work with “config version mismatch”; the other half applies v3 twice for some assets.
>
> **Questions for you to answer:**
> 1. What systems are **impacted**? What would you check in the first 10 minutes in a real incident?
> 2. Explain **two separate bugs** if present: why skips happen, and why duplicates happen.
> 3. **Fix both** without rewriting the service. `go test ./...` and `go test ./... -race` must pass.
> 4. During rollout, should a **v2 agent** ever apply a **v3** job? Under what rule? Defend your code.
> 5. **Postmortem (oral):** timeline, root cause, why tests/alerting missed it, one preventive action.

**Follow-up twist (interviewer reads after ~55 min):**

> Customer **revoked the cloud API key**. Agents are burning CPU retrying. What do you change so we **fail safely** and don’t hot-loop—without undoing your rollout fix?

---

### A3. Services screening — duplicate orders on client retry (60 min, no kit repo yet)

> `POST /orders` is idempotent on `client_request_id` in docs, but after last week’s deploy finance sees **duplicate orders** when mobile clients timeout and **retry the same request**.
>
> **Answer:**
> 1. Impact?
> 2. Find the bug (API, DB, or both).
> 3. Fix + regression test for “two identical retries → one order.”
> 4. How would you **prove** the fix in staging?

---

### A4. Services deep dive — latency + connection leak (90 min, no kit repo yet)

> After a “small” cache config deploy, **`POST /events` p99** went from 50ms to **4s**. CPU is fine; **DB connections are at max**. Only writes are slow.
>
> **Answer:**
> 1. Impact and blast radius?
> 2. Localize using code + tests (starter service provided).
> 3. Fix + test that fails before / passes after.
> 4. What metric or alert would have paged you **before** customers noticed?

**Twist:**

> We added a **read replica** with **2s lag**. Some users see stale reads; writes still flaky. Does your fix still hold? What else?

---

### A5. Full-stack screening — checkout success, cart not cleared (60 min)

> Users see **checkout success**, but the **cart badge** stays wrong until refresh. Warehouse reports **oversell** on high-traffic SKUs.
>
> **Answer:**
> 1. User-visible impact?
> 2. Trace **UI → API → inventory**. Where does state diverge?
> 3. Fix + at least one automated test (API or UI).
> 4. How did you use AI—and what did you **verify** yourself?

---

### A6. Data screening — revenue +4% vs source (60 min)

> Nightly reconciliation: warehouse revenue is **4% higher** than source. Change merged Tuesday: **dedup key** update.
>
> **Answer:**
> 1. Is this wrong for finance, funnels, or both? Impact?
> 2. Find **double-count or watermark** bug in ingest.
> 3. Fix + fixture test with **duplicate events**.
> 4. How do you **replay one hour** without double-counting?

---

### A7. System design (60 min, oral — any track)

> You fixed the incident from the coding round. **At 2am**, the same symptom returns for **one region only**. Walk through: **first three checks**, mitigation in 30 minutes, proper fix next week, and **what you would not delegate to AI** on the bridge.

---

## Part B — Live interviewer questions (ask during debug)

Pick 5–8 per session. Do not read as a quiz; use when relevant.

### Triage & impact

1. “In one sentence, what’s broken for the customer?”
2. “What’s **not** broken—what can you rule out already?”
3. “If we roll back the last deploy, what symptom would change?”
4. “What’s the **blast radius**—one tenant, one region, or everything?”

### Localization

5. “What’s your **current hypothesis**? What would falsify it?”
6. “Show me the **exact code path** from queue/API call to side effect.”
7. “What does this **failing test** assert? Why is it failing?”
8. “What would you look at in **logs/metrics** if this were production?”

### AI / E2E workflow

9. “What did you just ask the AI to do? Why that prompt?”
10. “That suggestion from the model—how will you **prove** it right or wrong?”
11. “Would you **ship** that diff as-is? What’s missing?”
12. “What part of this incident would you **never** let AI decide alone?”

### Fix & testing

13. “Why is this the **smallest** fix that’s safe?”
14. “What test should have caught this **before** deploy?”
15. “Run the tests again and talk me through the output.”
16. “What happens on **retry** after your fix? Walk through two attempts.”

### Rollout / platform (deep dive)

17. “During a mixed v2/v3 fleet, **who** is allowed to process which job?”
18. “Is this idempotent under **at-least-once** delivery? Prove it.”

---

## Part C — Closing questions (last 5 minutes)

1. “Give a **30-second postmortem**: cause, fix, follow-up.”
2. “Name **one metric** and **one log line** you’d add tonight.”
3. “If you had another hour, what would you refactor—not just patch?”
4. “How did AI help vs hurt on this exercise?”

---

## Quick map: which question needs which repo

| Question ID | Needs `interview-kit` repo? |
|-------------|----------------------------|
| A1 | Yes — `platform-screening-duplicate-work` or `system-repair/01-duplicate-webhook-deliveries` |
| A2 | Yes — `platform-deep-dive-stuck-rollout` or `system-repair/06-stuck-config-rollout` |
| A3–A7 | No — provide your own starter or oral only (A7) |
| **SR-01, SR-02, SR-06** | Yes — `system-repair/01|02|06-*` (see `system-repair/README.md`) |
| **SR-M01…M10** | Yes — clone `interview-terminal`, use `marketplace/` (site: System repair → Marketplace) |

---

## Part D — System repair at scale (60–90 min each)

**Tracks:**

1. [Cappy Marketplace](https://github.com/databahn-ai/interview-terminal/tree/main/marketplace) in **interview-terminal** — ten incidents (pytest, multi-module app). Site: **System repair → Marketplace**.
2. **Go platform** — multi-package services **01**, **02**, **06** only (single-file stubs were removed).

For **Go**, give one folder under `system-repair/`. They run `go test ./...`; failing tests are the incident. Paste **Incident** from that folder’s `README.md`.

| ID | Folder | Primary failing test |
|----|--------|----------------------|
| SR-01 | `system-repair/01-duplicate-webhook-deliveries/` | `TestRetryStormDoesNotDuplicateSideEffects` |
| SR-02 | `system-repair/02-duplicate-checkout-retry/` | `TestIdempotentCheckoutRetry` |
| SR-06 | `system-repair/06-stuck-config-rollout/` | `TestMixedFleet_NoDuplicateApply` |

**Build / algorithm interviews** (e.g. Bloom filter, heap top-K): use **interview-terminal Round 1** or add from `BACKLOG-IMPLEMENTATION.md` — not the system-repair Go folders.