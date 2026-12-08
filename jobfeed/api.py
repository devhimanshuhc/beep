"""HTTP API for the job feed. Run: uvicorn jobfeed.api:app"""
from typing import Optional

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from jobfeed.feed import load, search

JOBS = load()

app = FastAPI(title="Job feed")

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse("/docs")

@app.get("/jobs")
def jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
