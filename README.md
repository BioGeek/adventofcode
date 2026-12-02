# adventofcode
My [Advent Of Code](https://adventofcode.com/) solutions in Python.

| Year | days completed | stars collected   |
|---|---|---|
| 2026 | ![](https://img.shields.io/badge/days%20completed-1-red&year=2026) | ![](https://img.shields.io/badge/stars%20⭐-2-yellow&year=2026) |
| 2025 | ![](https://img.shields.io/badge/days%20completed-2-red&year=2025) | ![](https://img.shields.io/badge/stars%20⭐-5-yellow&year=2025) |
| 2024 | ![](https://img.shields.io/badge/days%20completed-5-red&year=2024) | ![](https://img.shields.io/badge/stars%20⭐-10-yellow&year=2024) |
| 2023 | ![](https://img.shields.io/badge/days%20completed-2-red&year=2023) | ![](https://img.shields.io/badge/stars%20⭐-5-yellow&year=2023) |
| 2022 | ![](https://img.shields.io/badge/days%20completed-6-red&year=2022) | ![](https://img.shields.io/badge/stars%20⭐-12-yellow&year=2022) |
| 2021 | ![](https://img.shields.io/badge/days%20completed-8-red&year=2021) | ![](https://img.shields.io/badge/stars%20⭐-17-yellow&year=2021) |
| 2020 | ![](https://img.shields.io/badge/days%20completed-8-red&year=2020) | ![](https://img.shields.io/badge/stars%20⭐-18-yellow&year=2020) |
| 2019 | ![](https://img.shields.io/badge/days%20completed-6-red&year=2019) | ![](https://img.shields.io/badge/stars%20⭐-14-yellow&year=2019) |
| 2018 | ![](https://img.shields.io/badge/days%20completed-5-red&year=2018) | ![](https://img.shields.io/badge/stars%20⭐-10-yellow&year=2018) |
| 2017 | ![](https://img.shields.io/badge/days%20completed-6-red&year=2017) | ![](https://img.shields.io/badge/stars%20⭐-13-yellow&year=2017) |
| 2016 | ![](https://img.shields.io/badge/days%20completed-15-red&year=2016) | ![](https://img.shields.io/badge/stars%20⭐-30-yellow&year=2016) |
| 2015 | ![](https://img.shields.io/badge/days%20completed-12-red&year=2015) | ![](https://img.shields.io/badge/stars%20⭐-27-yellow&year=2015) |

## Development

```sh
make install   # uv sync --dev && pre-commit install
make lint      # pre-commit run --all-files (isort, black, flake8, mypy, ...)
make tests     # pytest
```

Solutions live in one folder per year (`2025/day01.py`, ...) with puzzle input in
`<year>/data/dayNN.txt`. Each solution has a `main(part=1)` function that returns the answer.

### Session cookie

The scripts below talk to adventofcode.com as you, using your session cookie: log in, open
your browser's developer tools and copy the value of the `session` cookie. Either export it
as `AOC_SESSION` or save it in `~/.config/aocd/token`. The scheduled workflow reads it from
the `AOC_SESSION` repository secret. When the cookie expires the scripts say so; update it
in both places.

## Solving a puzzle

1. `make day` creates today's `<year>/dayNN.py` from [`scripts/template.py`](scripts/template.py),
   downloads your input to `<year>/data/dayNN.txt` and, on the first day of a new year, adds
   the year to the badge table above. Use `make day YEAR=2026 DAY=2` for another day.
   Existing files are left alone.
2. Fill in `part1` and `part2`, put the example from the puzzle in `data` under
   `if __name__ == "__main__":` with its expected results, and run
   `uv run python <year>/dayNN.py`.
3. After submitting, `make answers` adds the answers adventofcode.com accepted to
   `tests/expected.json`, so `make tests` checks them from then on. Answers already there are
   never changed.

If a part's solution doesn't produce the accepted answer yet (too slow, say), list it in
`tests/known_incomplete_solutions.json` to skip its test.

## Automation

- **Tests** ([`main.yml`](.github/workflows/main.yml)) runs the pre-commit hooks and the tests
  on every push.
- **Update AoC Badges** ([`badges.yml`](.github/workflows/badges.yml)) runs every day from 1
  to 25 December at 22:41 UTC, late in the evening so it includes that day's stars, and on
  demand with `gh workflow run badges.yml`. It updates the badge table for every year
  (`make badges` does the same locally) and adds the answers of newly solved puzzles to
  `tests/expected.json` (`make answers`), then commits both.

A new year needs no setup: linting, formatting, type checking, tests and the workflows all
find year folders and badge rows automatically.
