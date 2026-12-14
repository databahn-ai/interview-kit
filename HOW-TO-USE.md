# How to run this interview (concrete steps)

## 1. Pick an exercise

| Round | Folder | Failing tests |
|-------|--------|----------------|
| 60 min screening | `platform-screening-duplicate-work/` or `system-repair/01-duplicate-webhook-deliveries/` | `TestRetryStormDoesNotDuplicateSideEffects` |
| 90 min deep dive | `platform-deep-dive-stuck-rollout/` or `system-repair/06-stuck-config-rollout/` | `TestMixedFleet_NoDuplicateApply`, `TestMixedFleet_v2AgentEventuallyAppliesWhenCompatible` |
| System repair (Go) | `system-repair/01`, `02`, or `06` | See `system-repair/README.md`; `./system-repair/verify-starters.sh` |
| System repair (Marketplace) | clone `interview-terminal`, `marketplace/` | Site: System repair → Marketplace (M01–M10) |

## 2. Email to candidate (copy)

**Subject:** Technical interview — debug exercise

Hi \<name\>,

For your upcoming interview, you’ll debug a small Go service (production-style incident). Please have Go 1.22+ installed.

- AI tools are welcome; we’ll ask you to share screen including any AI you use.
- Read `candidate-policy.md` (attached or linked).

At the start of the round we’ll share a zip/repo link. Run `go test ./...` — failing tests are part of the scenario.

Thanks,  
\<recruiter\>

## 3. Zip for candidate (exclude secrets)

```bash
cd interview-kit/platform-screening-duplicate-work
zip -r ../candidate-screening.zip . -x INTERVIEWER.md
```

Send **only** `candidate-screening.zip` + `candidate-policy.md`.

## 4. Interviewer prep (15 min before)

1. Read `INTERVIEWER.md` in that folder (root cause + perturbation).
2. Read `interviewer-script.md` once.
3. Locally: `go test ./...` — confirm expected failures.
4. Optional: skim `internal/reference-solution/` **after** you’ve tried the exercise yourself (do not share with candidate).

## 5. During the call

- Paste the **Incident** section from the exercise `README.md` into chat.
- Follow timings in `interviewer-script.md`.
- Score on `scorecard.md` before you hang up.

## 6. Internal calibration (reference fix)

Reference implementations (for hiring committee only):

- `platform-screening-duplicate-work/internal/reference-solution/`
- `platform-deep-dive-stuck-rollout/internal/reference-solution/`

These are not imported by tests; copying them into `processor.go` / `agent.go` should make tests pass.