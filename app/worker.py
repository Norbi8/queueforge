import json, logging, os, time
from datetime import datetime, timezone
from redis import Redis
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Job

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log=logging.getLogger("queueforge.worker")
engine=create_engine(os.getenv("DATABASE_URL", "postgresql+psycopg://queueforge:change-me-local-only@db:5432/queueforge"), pool_pre_ping=True)
Session=sessionmaker(bind=engine)
r=Redis.from_url(os.getenv("REDIS_URL", "redis://redis:6379/0"), decode_responses=True)

def process(text: str) -> str:
    if text == "FAIL_TEST":
        raise ValueError("Intentional test failure")

    cleaned = " ".join(text.split())
    words = len(cleaned.split())
    chars = len(cleaned)
    reversed_text = cleaned[::-1]

    return f"words={words}; characters={chars}; reversed={reversed_text}"

def main():
    log.info("Worker started; waiting for jobs")
    while True:
        try:
            item=r.blpop("queueforge:jobs", timeout=5)
            if not item: continue
            payload=json.loads(item[1]); job_id=int(payload["job_id"])
            with Session() as db:
                job=db.get(Job, job_id)
                if not job or job.status != "queued": continue
                job.status="processing"; db.commit()
                try:
                    job.result=process(job.text); job.status="completed"; job.error=None
                except Exception as exc:
                    job.status="failed"; job.error=str(exc)[:500]
                job.updated_at=datetime.now(timezone.utc); db.commit()
                log.info("Processed job_id=%s status=%s", job_id, job.status)
        except Exception:
            log.exception("Worker loop error; retrying in 3 seconds")
            time.sleep(3)
if __name__ == "__main__": main()
