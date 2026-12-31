"""Checks the notices the app (3.0 and later) reads. A mistake here would hide a notice without a word, so it stops the publishing."""
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
REQUIRED = {"id", "kind", "title", "body", "start", "end"}
OPTIONAL = {"homeEnd", "minVersion", "maxVersion", "button", "link", "open"}
TIME = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\+\d\d:\d\d|Z)"
problems = []

for name in ("notices.json", "notices-test.json"):
    text = (root / name).read_bytes()
    if len(text) > 64_000:
        problems.append(f"{name}: larger than 64,000 bytes, the app would not read it")
    file = json.loads(text)
    ids = set()
    for index, notice in enumerate(file["notices"]):
        where = f"{name} #{index + 1} ({notice.get('id', 'no id')})"
        def wrong(what):
            problems.append(f"{where}: {what}")
        keys = set(notice)
        if REQUIRED - keys: wrong(f"missing {sorted(REQUIRED - keys)}")
        if keys - REQUIRED - OPTIONAL: wrong(f"unknown {sorted(keys - REQUIRED - OPTIONAL)}")
        if any(not isinstance(value, str) or not value.strip() for value in notice.values()):
            wrong("every value must be text that is not empty")
            continue
        if REQUIRED - keys: continue
        if notice["id"] in ids: wrong("this id is used twice")
        ids.add(notice["id"])
        if notice["kind"] not in ("urgent", "news"): wrong("kind must be urgent or news")
        if len(notice["title"]) > 30: wrong(f"title has {len(notice['title'])} letters, 30 at most")
        if len(notice["body"]) > 140: wrong(f"body has {len(notice['body'])} letters, 140 at most")
        if not all(re.fullmatch(TIME, notice[key]) for key in ("start", "end")):
            wrong("start and end must look like 2027-01-05T10:00:00+09:00")
        else:
            start, end = (datetime.fromisoformat(notice[key].replace("Z", "+00:00")) for key in ("start", "end"))
            home = end
            if "homeEnd" in notice:
                if re.fullmatch(TIME, notice["homeEnd"]): home = datetime.fromisoformat(notice["homeEnd"].replace("Z", "+00:00"))
                else: wrong("homeEnd must look like 2027-01-05T10:00:00+09:00")
            if not start < home <= end: wrong("the order must be start, homeEnd, end")
            if home - start > timedelta(days=60): wrong("longer than 60 days on Home")
            if end - start > timedelta(days=400): wrong("longer than 400 days")
        for key in ("minVersion", "maxVersion"):
            if key in notice and not re.fullmatch(r"\d+(\.\d+){1,2}", notice[key]): wrong(f"{key} must look like 3.0.1")
        if ("button" in notice) != (("link" in notice) != ("open" in notice)): wrong("a button needs either link or open, and these need a button")
        if notice.get("open", "plus") != "plus": wrong("open can only be plus")
        if "link" in notice:
            link = urlsplit(notice["link"])
            if link.scheme != "https" or link.netloc not in ("jikyuchan.com", "apps.apple.com"):
                wrong("link must lead to https://jikyuchan.com or https://apps.apple.com")

if problems:
    sys.exit("\n".join(problems))
print("PASS: notices")
