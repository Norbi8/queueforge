# Architecture

QueueForge accepts text-processing jobs through a FastAPI HTTP API. The API stores each job in PostgreSQL and pushes its identifier to Redis. A separate worker consumes the queue, normalizes the text, calculates word/character counts and a reversed-text result, then stores the result and final status in PostgreSQL.

```text
Client -> FastAPI -> PostgreSQL
             |          ^
             v          |
            Redis -> Worker

Prometheus (starter config)     Grafana (dashboard UI)
```

This separation makes request handling quick while the worker performs processing asynchronously. PostgreSQL is the source of truth; Redis is a transient work queue.
