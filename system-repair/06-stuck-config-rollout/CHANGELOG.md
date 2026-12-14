# Changelog

## a1b9c2d — fleet-controller (2025-12-10)

- Rollout target bumped to config **v3**
- **Behavior change:** agents refuse to apply if `job.ConfigVersion != agent.CurrentVersion` (intended to prevent skew)

## prior

- Config **v2** — default job schema