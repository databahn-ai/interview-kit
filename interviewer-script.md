# Interviewer script (debug + AI E2E)

## Open (read verbatim, ~60 seconds)

> “This is a production-style debug exercise. You’ll get symptoms and a small Go codebase. Your job is to state impact, find root cause, fix it with a minimal change, and make tests pass—including adding or tightening a test if needed. AI is allowed and encouraged; please keep AI visible on screen and talk through what you’re doing. I’ll add a twist later like a follow-up symptom. Ready? I’ll paste the incident in chat and you can clone the repo.”

## Screening timeline (60 min)

| Min | You do |
|-----|--------|
| 0–3 | Open script; confirm screen share + AI visible |
| 3–8 | Candidate reads README; answer only clarifying questions (don't hint) |
| 8–12 | Ask: “What’s the user-visible impact? What components might be involved?” |
| 12–40 | Silent unless: “What are you testing next?” / “What did the model suggest—do you believe it?” |
| 40–48 | **Perturbation** (screening): read from exercise `INTERVIEWER.md` |
| 48–55 | Ask: “Walk me through your fix line by line” + “What would you alert on?” |
| 55–60 | Score using `scorecard.md`; write 2 evidence bullets per dimension |

## Deep dive timeline (90 min)

| Min | You do |
|-----|--------|
| 0–10 | Open + impact questions |
| 10–55 | Debug / fix; light probes |
| 55–70 | **Major perturbation** from `INTERVIEWER.md` |
| 70–82 | “Run tests with `-race`” + postmortem: cause, fix, one follow-up |
| 82–90 | Score + AI E2E checklist |

## Probe bank (use anytime)

1. “Before you change more code—how do you reproduce the failure?”
2. “If this went to prod tonight, what’s the blast radius?”
3. “That came from AI—what would prove it wrong?”
4. “What test should fail before your fix and pass after?”
5. “What would you **not** ask AI to decide on this incident?”

## AI E2E — tick during session

See checklist in `scorecard.md`.