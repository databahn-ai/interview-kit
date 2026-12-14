# Implementation problems backlog (interview-terminal)

Use these for **build-from-contract** interviews (real algorithms, not one-file debug toys). They fit **Round 1 — Algorithm / fundamentals** on the practice site, with starter module + tests like `round-1/13-lru-cache/`.

## Ready on the site today

Examples already in the bank: LRU cache, dependency resolution, rolling window, retry backoff planner, search ranking, etc. (`problems/round-1/`).

## Proposed additions (you can supply more like these)

| ID | Title | Skills | Notes |
|----|--------|--------|--------|
| R1-26 | Counting Bloom filter | probabilistic DS, bit ops, hash fns | `Add`, `MaybeContains`; configurable `m`, `k`; no false negatives |
| R1-27 | Top-K with min-heap | heaps, streaming | Fixed memory vs exact sort |
| R1-28 | Consistent hash ring | hashing, redistribution | Add/remove node; minimal key movement |
| R1-29 | Rate limiter (token bucket) | concurrency optional | `allow(key, now)` contract + burst |
| R1-30 | Merkle diff for file sets | trees, hashing | Compare two roots; list changed paths |

When you add one to interview-terminal:

1. `problems/round-1/NN-name.md` with contract + review task (see `docs/editorial/assignment-standard.md`).
2. `round-1/NN-name/` starter with deliberate gaps; tests encode the contract.
3. `solutions/round-1/NN-name/` reference.
4. Bump Round 1 count in `scripts/generate_manifest.py` and regenerate manifest + site.

**System repair** stays for **debugging existing multi-file systems** (marketplace + Go platform exercises above), not greenfield 20-line puzzles.