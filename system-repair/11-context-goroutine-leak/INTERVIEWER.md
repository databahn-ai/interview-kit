# Interviewer — memory growth on canceled requests

Select on ctx.Done() at start; don't run heavy if already canceled.
