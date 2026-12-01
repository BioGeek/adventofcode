import math
from collections import Counter


def three_most_common(IDs: str) -> int:
    return math.prod(int(id_) for id_, _ in Counter(IDs.splitlines()).most_common(3))


def three_least_common(IDs: str) -> int:
    return math.prod(
        int(id_)
        for id_, _ in sorted(
            Counter(IDs.splitlines()).most_common(), key=lambda x: x[1]
        )[:3]
    )


def main(part: int = 1) -> int:
    with open("2026/data/day01.txt") as f:
        IDs = f.read()
    if part == 1:
        return three_most_common(IDs)
    else:
        return three_least_common(IDs)


if __name__ == "__main__":
    IDs = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

    assert three_most_common(IDs) == 186276
    assert three_least_common(IDs) == 193050

    print(main())
    print(main(part=2))
