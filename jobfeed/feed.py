"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = (city or "").strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            (j.get("company") or "").strip().lower(),
            (j.get("title") or "").strip().lower(),
            normalize_city(j.get("city")).lower(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter, normalize, deduplicate, and sort jobs newest first."""
    if fresher_only:
        out = fresher_feed(jobs)
    else:
        out = [dict(j, city=normalize_city(j.get("city"))) for j in dedupe(jobs)]

    city_filter = normalize_city(city) if city and str(city).strip() else None
    role_filter = str(role_contains).strip().lower() if role_contains and str(role_contains).strip() else None

    if city_filter:
        out = [j for j in out if j["city"] == city_filter]
    if role_filter:
        out = [j for j in out if role_filter in (j.get("title") or "").lower()]

    with_date = sorted(
        (j for j in out if (j.get("posted_on") or "").strip()),
        key=lambda j: j["posted_on"].strip(),
        reverse=True,
    )
    without_date = [j for j in out if not (j.get("posted_on") or "").strip()]
    return with_date + without_date
