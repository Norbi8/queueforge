# Backup and recovery exercise

## Backup

Run `make backup`. The command exports the PostgreSQL database to a timestamped gzip file under `backups/`.

## Restore

1. Start the stack: `docker compose up -d`.
2. Restore: `make restore FILE=backups/<backup-file>.sql.gz`.
3. Verify: `docker compose exec db psql -U queueforge -d queueforge -c 'SELECT count(*) FROM jobs;'`.
4. Run `make smoke` to submit and process a new job.

The restore procedure must be tested on the student's machine before submission; a documented command is not evidence until its output is captured.
