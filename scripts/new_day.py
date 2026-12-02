"""Start a puzzle: create its solution file and download your puzzle input.

Creates YEAR/dayDD.py from scripts/template.py (an existing file is left
alone), downloads your input to YEAR/data/dayDD.txt, and adds a row for the
year to the README badge table if it is a new year.

Usage:
    python scripts/new_day.py            # today's puzzle
    python scripts/new_day.py 2026 2     # a specific day

Needs your session cookie in AOC_SESSION or ~/.config/aocd/token.
"""

import sys

import aoc
import update_badges

TEMPLATE = aoc.ROOT / "scripts" / "template.py"


def puzzle_from_args(args: list[str]) -> tuple[int, int]:
    if len(args) == 2:
        year, day = int(args[0]), int(args[1])
    elif not args:
        today = aoc.now()
        if today.month != 12 or today.day > 25:
            sys.exit("There is no puzzle today. Pass a year and day instead.")
        year, day = today.year, today.day
    else:
        sys.exit(__doc__)
    if not 1 <= day <= 25:
        sys.exit(f"Day {day} is not an Advent of Code day.")
    if not aoc.is_released(year, day):
        sys.exit(f"{year} day {day} has not been released yet.")
    return year, day


def main() -> None:
    year, day = puzzle_from_args(sys.argv[1:])
    year_dir = aoc.ROOT / str(year)

    solution = year_dir / f"day{day:02}.py"
    if solution.exists():
        print(f"{solution.relative_to(aoc.ROOT)} already exists.")
    else:
        code = TEMPLATE.read_text().replace("YYYY", str(year))
        code = code.replace("dayDD", f"day{day:02}")
        year_dir.mkdir(exist_ok=True)
        solution.write_text(code)
        print(f"Created {solution.relative_to(aoc.ROOT)}.")

    data = year_dir / "data" / f"day{day:02}.txt"
    if data.exists():
        print(f"{data.relative_to(aoc.ROOT)} already exists.")
    else:
        puzzle_input = aoc.get(f"/{year}/day/{day}/input")
        data.parent.mkdir(exist_ok=True)
        # Puzzle inputs end in a newline; drop it so the file holds just the input.
        data.write_text(puzzle_input.rstrip("\n"))
        print(f"Downloaded your input to {data.relative_to(aoc.ROOT)}.")

    if update_badges.add_year(year):
        print(f"Added a {year} row to the badge table in README.md.")

    print(f"Puzzle: https://adventofcode.com/{year}/day/{day}")


if __name__ == "__main__":
    main()
