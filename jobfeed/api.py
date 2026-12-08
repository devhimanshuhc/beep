"""HTTP API for the job feed. Run: uvicorn jobfeed.api:app"""
from pathlib import Path

from fastapi import FastAPI

from jobfeed.feed import load, search

JOBS = load(Path(__file__).resolve().parent.parent / "data" / "jobs.json")

app = FastAPI(title="Job feed")

@app.get("/jobs")
def jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
