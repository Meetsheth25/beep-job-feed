# Beep Job Feed (Backend)

## Project overview

This is a Python and Flask job feed API built for the Beep Engineering Backend track using the 325 fictional job posts in `data/jobs.json`. It fixes case-insensitive city alias matching, lowest-number minimum experience parsing, and case/whitespace/URL-tracking-insensitive duplicate detection, and exposes a newest-first search endpoint via `GET /jobs`.

## Live demo

- **Filtered Pune Data Analyst endpoint:** [https://beep-job-feed.onrender.com/jobs?city=Pune&q=analyst](https://beep-job-feed.onrender.com/jobs?city=Pune&q=analyst)
- **All fresher listings:** [https://beep-job-feed.onrender.com/jobs](https://beep-job-feed.onrender.com/jobs)

The filtered link returns HTTP `200` with the matching Pune `Data Analyst` listing (`id: "J156"`, Acme Labs, `0-2 yrs`). Link directly to `/jobs` because the base URL (`/`) has no route. *Note: hosted on a Render Free instance with `gunicorn`, so the first request after inactivity may take up to ~30–60 seconds to wake.*

## Run locally

```bash
pip install -r requirements.txt
python -m pytest -q
python app.py
```

Sample local request:

```bash
curl "http://127.0.0.1:5000/jobs?city=Pune&q=analyst"
```

## API usage

`GET /jobs` returns HTTP `200` with a JSON array of deduplicated fresher-friendly listings (0–1 years minimum experience) sorted newest first by `posted_on` (`[]` if nothing matches).

- `city` *(optional)*: case-insensitive city filter with alias normalization (e.g. `bangalore` -> `Bengaluru`, `gurgaon` -> `Gurugram`, `delhi` -> `New Delhi`, `navi mumbai` -> `Mumbai`).
- `q` *(optional)*: case-insensitive substring match against job `title`.

Examples:

```bash
# Unfiltered fresher feed
curl "http://127.0.0.1:5000/jobs"

# Filter by city (aliases supported)
curl "http://127.0.0.1:5000/jobs?city=bangalore"

# Combine city and title search
curl "http://127.0.0.1:5000/jobs?city=Pune&q=analyst"
```

## Implementation notes

See [NOTES.md](NOTES.md) for a concise summary of what broke, what changed, and what was replaced.
