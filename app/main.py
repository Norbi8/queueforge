from fastapi import FastAPI, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from .models import Job
from .schemas import JobCreate, JobOut
from .queue import enqueue
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response as RawResponse

Base.metadata.create_all(bind=engine)
JOBS_SUBMITTED = Counter("queueforge_jobs_submitted_total", "Number of submitted jobs")
app = FastAPI(title="QueueForge API", version="1.0.0", description="Asynchronous text-processing service")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/jobs", response_model=JobOut, status_code=201)
def create_job(payload: JobCreate, db: Session = Depends(get_db)):
    job = Job(text=payload.text, status="queued")
    db.add(job); db.commit(); db.refresh(job)
    JOBS_SUBMITTED.inc()
    try:
        enqueue(job.id)
    except Exception as exc:
        job.status = "failed"; job.error = "Queue unavailable"; db.commit()
        raise HTTPException(status_code=503, detail="Background queue unavailable") from exc
    return job

@app.get("/jobs", response_model=list[JobOut])
def list_jobs(db: Session = Depends(get_db)):
    return db.query(Job).order_by(Job.id.desc()).limit(100).all()

@app.get("/jobs/{job_id}", response_model=JobOut)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(Job, job_id)
    if not job: raise HTTPException(status_code=404, detail="Job not found")
    return job

@app.post("/jobs/{job_id}/retry", response_model=JobOut)
def retry_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(Job, job_id)
    if not job: raise HTTPException(status_code=404, detail="Job not found")
    if job.status != "failed": raise HTTPException(status_code=409, detail="Only failed jobs can be retried")
    job.status="queued"; job.error=None; job.result=None; db.commit(); db.refresh(job)
    enqueue(job.id)
    return job

@app.get("/metrics", include_in_schema=False)
def metrics():
    return RawResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)
