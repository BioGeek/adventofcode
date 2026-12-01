"""Fill in tests/expected.json with the answers accepted on adventofcode.com.

Puzzle inputs differ per account, so the expected answers have to be your own.
Once you solve a puzzle, its page shows "Your puzzle answer was ...". For every
dayNN.py solution that is still missing an expected answer, this script fetches
that page with your session cookie and records the answers shown there.
Answers already in expected.json are never changed.

Usage:
    AOC_SESSION=<session cookie> python scripts/fetch_answers.py

Only the standard library is used, so no environment needs to be set up first.
"""

import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = ROOT / "tests" / "expected.json"
ANSWER = re.compile(r"Your puzzle answer was <code>([^<]*)</code>")
# Only pages fetched while logged in have a logout link. Without it, a missing
# answer means the cookie is invalid, not that the puzzle is unsolved.
LOGGED_IN = "/auth/logout"
# Puzzles unlock at midnight US Eastern time (UTC-5).
AOC_TZ = timezone(timedelta(hours=-5))
# Seconds between requests, to go easy on the Advent of Code servers.
DELAY = 3
USER_AGENT = "adventofcode-expected-answers-fetcher"


def is_released(year: int, day: int) -> bool:
    return datetime.now(AOC_TZ) >= datetime(year, 12, day, tzinfo=AOC_TZ)


def days_missing_answers(expected: dict) -> list[tuple[int, int]]:
    days = []
    for year_dir in sorted(ROOT.glob("20[0-9][0-9]")):
        for solution in sorted(year_dir.glob("day[0-9][0-9].py")):
            year, day = int(year_dir.name), int(solution.stem[3:])
            known = expected.get(str(year), {}).get(str(day), {})
            if len(known) < 2 and is_released(year, day):
                days.append((year, day))
    return days


def fetch_answers(year: int, day: int, session: str) -> list[str]:
    request = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}",
        headers={"Cookie": f"session={session}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            page = response.read().decode()
    except urllib.error.HTTPError as error:
        # Advent of Code answers a malformed session cookie with a 500.
        sys.exit(
            f"Fetching {request.full_url} failed with HTTP {error.code}. "
            "Check that AOC_SESSION is a valid session cookie."
        )
    if LOGGED_IN not in page:
        sys.exit("Not logged in: AOC_SESSION is invalid or has expired.")
    return [html.unescape(answer) for answer in ANSWER.findall(page)]


def parse(answer: str) -> int | str:
    return int(answer) if re.fullmatch(r"-?\d+", answer) else answer


def save(expected: dict) -> None:
    def by_number(item):
        return int(item[0])

    ordered = {
        year: {
            day: dict(sorted(parts.items(), key=by_number))
            for day, parts in sorted(days.items(), key=by_number)
        }
        for year, days in sorted(expected.items(), key=by_number)
    }
    EXPECTED.write_text(
        json.dumps(ordered, indent=4, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def main() -> None:
    session = os.environ.get("AOC_SESSION")
    if not session:
        sys.exit("Set AOC_SESSION to your adventofcode.com session cookie.")

    expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
    added = 0
    for i, (year, day) in enumerate(days_missing_answers(expected)):
        if i:
            time.sleep(DELAY)
        known = expected.setdefault(str(year), {}).setdefault(str(day), {})
        for part, answer in enumerate(fetch_answers(year, day, session), start=1):
            if str(part) not in known:
                known[str(part)] = parse(answer)
                added += 1
                print(f"{year} day {day} part {part}: {answer}")
        if not known:
            del expected[str(year)][str(day)]

    if added:
        save(expected)
    print(f"Added {added} answer(s) to {EXPECTED.relative_to(ROOT)}.")


if __name__ == "__main__":
    main()
