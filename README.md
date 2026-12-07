# job-feed-starter

A small Python job feed and Flask API. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts), filters fresher-friendly roles, deduplicates posts, and supports city/title search sorted newest first.

## Install

```bash
pip install -r requirements.txt
```

## Run tests

```bash
python -m pytest -q
```

(`python -m pytest -q` ensures the repository root is on `sys.path` and works even when the `pytest` executable is not on `PATH`.)

## Run the API server

```bash
python app.py
```

The server listens on `http://127.0.0.1:5000` (or the `PORT` environment variable) and loads `data/jobs.json` relative to `app.py`, independent of the working directory.

## Sample API request

```bash
curl "http://127.0.0.1:5000/jobs?city=Pune&q=analyst"
```

Returns HTTP 200 with a JSON array of matching jobs sorted newest first (or `[]` when nothing matches).
