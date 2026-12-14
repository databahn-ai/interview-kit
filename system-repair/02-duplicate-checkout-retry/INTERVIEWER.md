# Interviewer — duplicate checkout on client retry

Root cause: creates order before idempotency check. Fix: return existing order when key seen.
