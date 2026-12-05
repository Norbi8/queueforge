import os
os.environ["DATABASE_URL"] = "sqlite:////tmp/test_queueforge.db"
os.environ["REDIS_URL"] = "redis://localhost:6379/15"
from fastapi.testclient import TestClient
from app.main import app
import app.main as main_module

def test_health():
    assert TestClient(app).get("/health").json() == {"status": "ok"}

def test_create_and_get_job(monkeypatch):
    monkeypatch.setattr(main_module, "enqueue", lambda job_id: None)
    client=TestClient(app)
    response=client.post("/jobs", json={"text":"hello devops"})
    assert response.status_code == 201
    job=response.json()
    assert job["status"] == "queued"
    fetched=client.get(f"/jobs/{job['id']}")
    assert fetched.status_code == 200 and fetched.json()["text"] == "hello devops"

def test_missing_job():
    assert TestClient(app).get("/jobs/999999").status_code == 404
