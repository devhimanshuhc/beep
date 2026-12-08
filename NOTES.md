Live: https://beep-ri0u.onrender.com/jobs?city=Pune&q=analyst
Broke: normalize_city looked up aliases case-sensitively, so "Bangalore" never became "Bengaluru".
Broke: min_years took the last number in a range, so "0-2 yrs" read as 2 and fresher posts were dropped.
Broke: dedupe compared raw company/title/city, so "Data Analyst"/"pune" and "DATA ANALYST"/"Pune" both stayed.
Changed: fixed all three (min() of the numbers; dedupe key lowercased, stripped, city via normalize_city; utm_* params stripped from urls).
Changed: added search() and a FastAPI GET /jobs (city, q, fresher_only) with tests in tests/test_search.py; pytest.ini so plain `pytest -q` works; load() finds data/jobs.json from any cwd; render.yaml.
Threw away: putting the url in the dedupe key. 44 company/title/city groups have different base urls, so it stopped real duplicates from merging; the url now only gets utm cleaned.
Limits: Render free tier sleeps, so the first hit after idle is slow. dedupe keeps the first-seen post, not the newest.
Limits: some "Senior" titles are tagged Fresher/Internship in the data; left as is since experience is the source of truth.
Not done: frontend track.
