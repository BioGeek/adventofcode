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

## Starting a new year

Linting, formatting, type checking and tests find year folders automatically, so a new
year only needs:

1. Create the folder and the first day, e.g. copy the previous year's `day01.py` to
   `2027/day01.py`. Put your puzzle input in `2027/data/day01.txt`.
2. Add a row for the year at the top of the badge table above (copy an existing row,
   change the year in both `year=` parts and reset both counts to `0`).
3. Add a step for the year to `.github/workflows/badges.yml` (copy an existing
   `joblo2213/aoc-badges-action` step and change the year in `year:`, `starsRegex` and
   `daysCompletedRegex`). The workflow then fills in the counts every day from 1–25 December.
4. Once you have the answers, add them to `tests/expected.json` under the year so
   `make tests` checks them. Parts you haven't solved yet can be listed in
   `tests/known_incomplete_solutions.json` to skip them.
