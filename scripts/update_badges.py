"""Update the badge table in README.md with your Advent of Code progress.

Every year with a row in the table or a solutions folder is updated from your
private leaderboard, so a new year only needs a folder (scripts/new_day.py
creates one) to get a row. A day counts as completed once both stars are in.

Usage:
    python scripts/update_badges.py

Needs your session cookie in AOC_SESSION or ~/.config/aocd/token.
"""

import json
import re
import sys

import aoc

README = aoc.ROOT / "README.md"
# Your user id, which is also the id of your private leaderboard.
USER_ID = "23810"
ROW = re.compile(
    r"^\| (\d{4}) \| .*?days%20completed-(\d+)-red.*? \| "
    r".*?stars%20⭐-(\d+)-yellow.*? \|\n",
    re.MULTILINE,
)
ROW_TEMPLATE = (
    "| {year} "
    "| ![](https://img.shields.io/badge/days%20completed-{days}-red&year={year}) "
    "| ![](https://img.shields.io/badge/stars%20⭐-{stars}-yellow&year={year}) |\n"
)

Rows = dict[int, tuple[int, int]]


def read_rows(readme: str) -> Rows:
    return {
        int(year): (int(days), int(stars)) for year, days, stars in ROW.findall(readme)
    }


def write_rows(readme: str, rows: Rows) -> str:
    """Replace the table rows with `rows`, newest year first."""
    matches = list(ROW.finditer(readme))
    if not matches:
        sys.exit(f"No badge table found in {README.name}.")
    table = "".join(
        ROW_TEMPLATE.format(year=year, days=days, stars=stars)
        for year, (days, stars) in sorted(rows.items(), reverse=True)
    )
    return readme[: matches[0].start()] + table + readme[matches[-1].end() :]


def add_year(year: int) -> bool:
    """Add an empty row for `year` if the table has none. Returns True if added."""
    readme = README.read_text(encoding="utf-8")
    rows = read_rows(readme)
    if year in rows:
        return False
    rows[year] = (0, 0)
    README.write_text(write_rows(readme, rows), encoding="utf-8")
    return True


def progress(year: int) -> tuple[int, int]:
    """Return (days completed, stars) for `year`."""
    page = aoc.get(f"/{year}/leaderboard/private/view/{USER_ID}.json")
    try:
        member = json.loads(page)["members"][USER_ID]
    except (json.JSONDecodeError, KeyError):
        sys.exit(f"Could not read your {year} progress from the leaderboard.")
    days = sum("2" in parts for parts in member["completion_day_level"].values())
    return days, member["stars"]


def main() -> None:
    aoc.session()  # fail early if there is no cookie
    readme = README.read_text(encoding="utf-8")
    rows = read_rows(readme)
    years = set(rows) | {int(p.name) for p in aoc.year_dirs()}
    updated = {year: progress(year) for year in sorted(years, reverse=True)}
    for year, (days, stars) in updated.items():
        if rows.get(year) != (days, stars):
            print(f"{year}: {days} days completed, {stars} stars")
    new_readme = write_rows(readme, updated)
    if new_readme != readme:
        README.write_text(new_readme, encoding="utf-8")
    else:
        print("Badges are up to date.")


if __name__ == "__main__":
    main()
