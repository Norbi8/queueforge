import json, os
from redis import Redis

QUEUE_NAME = "queueforge:jobs"
def get_redis():
    return Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"), decode_responses=True)
def enqueue(job_id: int):
    get_redis().rpush(QUEUE_NAME, json.dumps({"job_id": job_id}))
