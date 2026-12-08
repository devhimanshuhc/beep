from jobfeed.feed import search

JOBS = [
    {"company": "Acme", "title": "Data Analyst", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1"},
    {"company": "ACME", "title": "data analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1?utm_source=feed"},
    {"company": "Beta", "title": "Business Analyst", "city": "bangalore", "experience": "Fresher", "posted_on": "2026-11-20", "url": "https://x/2"},
    {"company": "Gamma", "title": "Backend Engineer", "city": "Pune", "experience": "1-3 years", "posted_on": "2026-11-10", "url": "https://x/3"},
    {"company": "Delta", "title": "Senior Analyst", "city": "Gurgaon", "experience": "5+ years", "posted_on": "2026-11-30", "url": "https://x/4"},
]

def test_search_dedupes_and_sorts_newest_first():
    assert [j["company"] for j in search(JOBS)] == ["Beta", "Gamma", "Acme"]

def test_search_city_goes_through_normalize_city():
    assert [j["company"] for j in search(JOBS, city="Bangalore")] == ["Beta"]
    assert {j["company"] for j in search(JOBS, city="pune")} == {"Gamma", "Acme"}

def test_search_role_contains_is_case_insensitive():
    assert [j["company"] for j in search(JOBS, role_contains="ANALYST")] == ["Beta", "Acme"]

def test_search_combines_city_and_role():
    assert [j["company"] for j in search(JOBS, city="PUNE", role_contains="analyst")] == ["Acme"]

def test_search_without_fresher_filter_still_cleans_cities():
    res = search(JOBS, fresher_only=False)
    assert res[0]["company"] == "Delta" and res[0]["city"] == "Gurugram"
    assert len(res) == 4
