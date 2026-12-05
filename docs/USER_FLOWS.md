# User flows

1. **Submit and retrieve:** POST `/jobs` with text; API persists it and queues it; GET `/jobs/{id}` returns `queued`, `processing`, then `completed` with word count, character count and reversed text.
2. **List recent jobs:** GET `/jobs` returns the latest 100 jobs and their status.
3. **Failure and recovery:** if queue service is unavailable, submission returns HTTP 503 and marks the record failed. After the dependency is restored, POST `/jobs/{id}/retry` requeues a failed job. A worker crash leaves a job in `processing`; for this simple demonstration, operator recovery is to set it back to `queued` in PostgreSQL and reinsert its id into Redis.
