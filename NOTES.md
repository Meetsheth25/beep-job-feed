# Notes

- **What broke:** `normalize_city` looked up `CITY_ALIASES` without lowercasing, `min_years` used `nums[-1]` (picking the upper bound of ranges like `0-2 yrs`), and `dedupe` compared raw `(company, title, city)` without trimming, lowercasing, or normalizing city aliases.
- **What changed (`jobfeed/feed.py`):** Lowercased keys in `normalize_city`, replaced `nums[-1]` with `min(int(n) for n in nums)` in `min_years`, normalized/trimmed `(company, title, normalize_city(city))` in `dedupe` while keeping the first record and original URL, added `None`-safe reads and `encoding="utf-8"` in `load`, and added `search(jobs, city=None, role_contains=None, fresher_only=True)` sorting newest-first with equal-date order preserved and missing dates last.
- **What changed (API & deps):** Added `app.py` with `GET /jobs` (`city` -> `city`, `q` -> `role_contains`, resolving `data/jobs.json` via `Path(__file__)`) and `requirements.txt` (`flask`, `pytest`), keeping Flask separate from `jobfeed/feed.py`.
- **Discarded / replaced:** Only the faulty alias lookup, `nums[-1]` extraction, and raw dedupe key logic were replaced; no files or supplied tests were removed.
- **Note on tests:** `pytest` was not on `PATH` (and running `python -m pytest -q` also keeps the repo root on `sys.path`), so tests run via `python -m pytest -q`.
