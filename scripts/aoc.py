"""Shared helpers for the scripts that talk to adventofcode.com."""

import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Puzzles unlock at midnight US Eastern time (UTC-5).
AOC_TZ = timezone(timedelta(hours=-5))
# Where the session cookie is read from when AOC_SESSION is not set. This is the
# same file advent-of-code-data (aocd) uses.
TOKEN_FILE = Path.home() / ".config" / "aocd" / "token"
USER_AGENT = "adventofcode-repo-scripts"
# Seconds between requests, to go easy on the Advent of Code servers.
DELAY = 3

_last_request = 0.0


def session() -> str:
    token = os.environ.get("AOC_SESSION", "").strip()
    if not token and TOKEN_FILE.exists():
        token = TOKEN_FILE.read_text().strip()
    if not token:
        sys.exit(
            "Set AOC_SESSION to your adventofcode.com session cookie, "
            f"or save it in {TOKEN_FILE}."
        )
    return token


def now() -> datetime:
    return datetime.now(AOC_TZ)


def is_released(year: int, day: int) -> bool:
    return now() >= datetime(year, 12, day, tzinfo=AOC_TZ)


def year_dirs() -> list[Path]:
    return sorted(p for p in ROOT.glob("20[0-9][0-9]") if p.is_dir())


def get(path: str) -> str:
    """Fetch a page from adventofcode.com as the logged-in user."""
    global _last_request
    wait = _last_request + DELAY - time.monotonic()
    if wait > 0:
        time.sleep(wait)
    request = urllib.request.Request(
        f"https://adventofcode.com{path}",
        headers={"Cookie": f"session={session()}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode()
    except urllib.error.HTTPError as error:
        # A 400 or 500 usually means the session cookie is invalid or expired.
        body = error.read().decode(errors="replace").strip()
        sys.exit(f"Fetching {request.full_url} failed with HTTP {error.code}: {body}")
    finally:
        _last_request = time.monotonic()
