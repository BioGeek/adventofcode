from collections import Counter
from itertools import cycle, islice

COLOURS = "roygbv"


def waypoints():
    return cycle(COLOURS)


def follow(program: str, start=0) -> int:
    # print(f"lengtgh program: {len(program)}")
    iter_program = iter(program)
    point = next(iter_program)
    for index, waypoint in enumerate(waypoints()):
        if point == waypoint:
            # print(f"found {point} at index {index}")
            if index == 0:
                continue
            try:
                point = next(iter_program)
            except StopIteration:
                return index


def rearrange(program: str) -> str:
    distances = {v: k for (k, v) in enumerate(COLOURS[1:] + COLOURS[0], 1)}
    counts = Counter(program)
    return "".join(
        [
            k * counts[k]
            for k in sorted(counts.keys(), key=lambda k: distances[k], reverse=True)
        ]
    )


def main(part: int = 1) -> int:
    with open("2026/data/day02.txt") as f:
        program = f.read()
    if part == 1:
        return follow(program)
    else:
        return follow(rearrange(program))


if __name__ == "__main__":
    assert (
        "".join(list(islice(waypoints(), 48)))
        == "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    )

    assert follow("obbvb") == 16
    assert follow("roygbv") == 11, follow("roygbv")
    assert follow("vbgyor") == 30
    assert follow("vvvvvv") == 35

    print(main())

    assert rearrange("rybryb") == "rrbbyy"
    assert rearrange("vrvbvg") == "rvvvbg"
    assert rearrange("groovyyoyo") == "rvgyyyoooo"
    assert rearrange("roygbvroygbvroygbv") == "rrrvvvbbbgggyyyooo"

    assert follow(rearrange("rybryb")) == 32
    assert follow(rearrange("vrvbvg")) == 33
    assert follow(rearrange("groovyyoyo")) == 55
    assert follow(rearrange("roygbvroygbvroygbv")) == 103

    print(main(part=2))
