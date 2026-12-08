# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

Live API: https://beep-ri0u.onrender.com/jobs?city=Pune&q=analyst (docs at `/docs`; free tier, first hit after idle is slow).

Run locally:
```
pip install -r requirements.txt
pytest -q
uvicorn jobfeed.api:app --reload   # then open http://127.0.0.1:8000/jobs?city=Pune&q=analyst
```
`GET /jobs` takes `city`, `q` (title contains) and `fresher_only` (default true). See `ISSUE.md` and `NOTES.md`.

Session transcript (prompts + replies): [transcript/transcript.md](transcript/transcript.md) ([.docx](transcript/transcript.docx)).
