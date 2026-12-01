import heapq
import math
from collections import Counter
from operator import itemgetter
from pathlib import Path

DATA = Path(__file__).parent / "data" / "day01.txt"


def parse(text: str) -> Counter[int]:
    # split() ignores blank lines and stray whitespace
    return Counter(int(tok) for tok in text.split())


def product_most_common(counts: Counter[int], n: int = 3) -> int:
    return math.prod(id_ for id_, _ in counts.most_common(n))


def product_least_common(counts: Counter[int], n: int = 3) -> int:
    least = heapq.nsmallest(n, counts.items(), key=itemgetter(1))
    return math.prod(id_ for id_, _ in least)


def solve(text: str, part: int = 1) -> int:
    counts = parse(text)
    match part:
        case 1:
            return product_most_common(counts)
        case 2:
            return product_least_common(counts)
        case _:
            raise ValueError(f"part must be 1 or 2, got {part}")


def main() -> None:
    text = DATA.read_text()
    print(solve(text, 1))
    print(solve(text, 2))


if __name__ == "__main__":
    EXAMPLE = "57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76".replace(
        " ", "\n"
    )

    assert solve(EXAMPLE, 1) == 186276
    assert solve(EXAMPLE, 2) == 193050

    main()
