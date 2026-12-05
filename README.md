# QueueForge — DevOps beadandó

QueueForge is a small asynchronous text-processing service. Submit text through an HTTP API; a background worker calculates word/character counts and reverses the text, then stores the result in PostgreSQL. Redis is used as the job queue.

## Requirements
- Docker Desktop with Docker Compose
- (Optional) Python 3.12 for running tests locally

## Start locally

```bash
cp .env.example .env
docker compose up --build -d
docker compose ps
```

API docs: http://localhost:8080/docs
Prometheus: http://localhost:9090
Grafana: http://localhost:3000 (local demo login: admin / admin-local-only)

## Try it

```bash
curl -X POST http://localhost:8080/jobs -H 'Content-Type: application/json' -d '{"text":"Hello DevOps world"}'
curl http://localhost:8080/jobs
curl http://localhost:8080/jobs/1
```

A job moves through `queued` → `processing` → `completed`. `result` contains word count, character count and reversed text.

## Tests and smoke check

```bash
pip install -r requirements.txt
pytest -q
make smoke
```

## Stop / remove local data

```bash
docker compose down       # keeps database volume
docker compose down -v    # deletes local database and Grafana data
```

## Backup and restore

```bash
make backup
make restore FILE=backups/queueforge-YYYYMMDD-HHMMSS.sql.gz
```

Only restore into a disposable/local database after checking the target. See [recovery guide](docs/RECOVERY.md).

## Repository map
- `app/`: API, database models and worker
- `tests/`: automated API tests
- `.github/workflows/`: CI, image build, Trivy and SBOM
- `k8s/`, `helm/`, `gitops/`: Kubernetes and GitOps examples
- `iac/`, `ansible/`: infrastructure/configuration examples
- `observability/`: Prometheus starter configuration; `/metrics` exposes submitted-job counter
- `docs/SLI_SLO.md`: example SLI/SLO definitions
- `docs/`: architecture, decisions, user flows, evidence and recovery

## Important limitations
This is a course demonstration, not a production service. It has no authentication, uses local-only example credentials and has a minimal Prometheus configuration. Replace image references and database/Redis services with managed or secured equivalents before any public deployment. Kubernetes manifests are a deployment starter and require PostgreSQL and Redis to be provisioned separately.

## Before submission
Follow [the checklist](docs/SUBMISSION_CHECKLIST.md), run all commands yourself, and replace every TODO in `docs/EVIDENCE.md` with actual results. Do not claim that cloud, Kubernetes or GitOps deployment passed until you have executed it.
