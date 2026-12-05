import json, time, urllib.request
BASE="http://localhost:8080"
def request(path, data=None):
    req=urllib.request.Request(BASE+path, data=json.dumps(data).encode() if data else None, headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=5) as r: return json.load(r)
print("health:", request("/health"))
job=request("/jobs", {"text":"QueueForge smoke test"})
for _ in range(20):
    current=request(f"/jobs/{job['id']}")
    if current["status"] in ("completed","failed"): break
    time.sleep(1)
assert current["status"] == "completed", current
assert "words=3" in current["result"]
print("SMOKE OK", current)
