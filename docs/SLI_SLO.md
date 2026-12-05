# SLI / SLO

## Service-level indicators
- **Availability SLI:** successful `/health` HTTP responses divided by all `/health` requests during the measurement window.
- **Submission SLI:** accepted `POST /jobs` requests (HTTP 201) divided by all valid submission attempts.
- **Processing SLI:** jobs reaching `completed` divided by all jobs submitted in the same window.

## Initial objectives for the course demo
- Availability SLO: at least 99% over a 7-day observation window.
- Processing SLO: at least 95% of accepted jobs complete within 60 seconds under light test load.

The API exposes `queueforge_jobs_submitted_total` at `/metrics`. The current Prometheus starter configuration scrapes this endpoint. These are demonstration targets; collect real measurements before claiming they were met.
