# Architecture decisions

- **FastAPI:** small Python API with automatic OpenAPI documentation.
- **PostgreSQL:** durable job and result storage.
- **Redis:** lightweight queue between API and worker.
- **One worker:** sufficient for a single-student demonstration; can be scaled horizontally later.
- **Docker Compose:** simplest reproducible local environment. Kubernetes/Helm examples are provided for deployment practice.
- **No login:** authentication is outside the core assignment scope; the API is intended for a local/course demo and must not be exposed publicly as-is.
