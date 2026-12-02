"""
Improvements suggested by Claude:
1) follow can be arithmetic instead of a walk

Right now you step through every waypoint one at a time, so the run time grows with the answer rather
than with the input. Each move is really just a distance on a ring of 6. You go from position p to
target t, and landing on the same colour again costs a full lap (6, not 0):

```python
step = (t - p - 1) % 6 + 1
```

That one formula also replaces the index == 0 special case: the starting r costs 6, the same as any
repeat. Two smaller cleanups here: start is never used, and the commented-out prints can go.

2) rearrange is a fixed ordering

The distances dict turns out to sort the colours into the fixed order r v b g y o, so you can say that
directly:

```python
def rearrange(program: str) -> str:
    return ''.join(sorted(program, key=PART2_ORDER.index))
```

sorted is stable and the alphabet only has 6 letters, so this is clear and fast enough. If you want
to keep Counter, use ''.join(c * counts[c] for c in PART2_ORDER).
"""

from pathlib import Path

COLOURS = "roygbv"
POSITION = {c: i for i, c in enumerate(COLOURS)}
PART2_ORDER = "rvbgyo"
DATA = Path(__file__).parent / "data" / "day02.txt"


def follow(program: str) -> int:
    pos = total = 0
    for colour in program:
        target = POSITION[colour]  # KeyError on bad input instead of hanging
        total += (target - pos - 1) % len(COLOURS) + 1
        pos = target
    return total


def rearrange(program: str) -> str:
    return "".join(sorted(program, key=PART2_ORDER.index))


def main() -> tuple[int, int]:
    program = DATA.read_text().strip()
    return follow(program), follow(rearrange(program))


def test_follow():
    assert follow("obbvb") == 16
    assert follow("roygbv") == 11
    assert follow("vbgyor") == 30
    assert follow("vvvvvv") == 35


def test_rearrange():
    assert rearrange("rybryb") == "rrbbyy"
    assert rearrange("groovyyoyo") == "rvgyyyoooo"
    assert follow(rearrange("roygbvroygbvroygbv")) == 103


if __name__ == "__main__":
    part1, part2 = main()
    print(part1, part2)
