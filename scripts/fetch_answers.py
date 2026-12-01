"""Fill in tests/expected.json with the answers accepted on adventofcode.com.

Puzzle inputs differ per account, so the expected answers have to be your own.
Once you solve a puzzle, its page shows "Your puzzle answer was ...". For every
dayNN.py solution that is still missing an expected answer, this script fetches
that page and records the answers shown there. Answers already in
expected.json are never changed.

Usage:
    python scripts/fetch_answers.py

Needs your session cookie in AOC_SESSION or ~/.config/aocd/token.
"""

import html
import json
import re
import sys

import aoc

EXPECTED = aoc.ROOT / "tests" / "expected.json"
ANSWER = re.compile(r"Your puzzle answer was <code>([^<]*)</code>")
# Only pages fetched while logged in have a logout link. Without it, a missing
# answer means the cookie is invalid, not that the puzzle is unsolved.
LOGGED_IN = "/auth/logout"


def days_missing_answers(expected: dict) -> list[tuple[int, int]]:
    days = []
    for year_dir in aoc.year_dirs():
        for solution in sorted(year_dir.glob("day[0-9][0-9].py")):
            year, day = int(year_dir.name), int(solution.stem[3:])
            known = expected.get(str(year), {}).get(str(day), {})
            if len(known) < 2 and aoc.is_released(year, day):
                days.append((year, day))
    return days


def fetch_answers(year: int, day: int) -> list[str]:
    page = aoc.get(f"/{year}/day/{day}")
    if LOGGED_IN not in page:
        sys.exit("Not logged in: the session cookie is invalid or has expired.")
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
    aoc.session()  # fail early if there is no cookie
    expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
    added = 0
    for year, day in days_missing_answers(expected):
        known = expected.setdefault(str(year), {}).setdefault(str(day), {})
        for part, answer in enumerate(fetch_answers(year, day), start=1):
            if str(part) not in known:
                known[str(part)] = parse(answer)
                added += 1
                print(f"{year} day {day} part {part}: {answer}")
        if not known:
            del expected[str(year)][str(day)]

    if added:
        save(expected)
    print(f"Added {added} answer(s) to {EXPECTED.relative_to(aoc.ROOT)}.")


if __name__ == "__main__":
    main()
