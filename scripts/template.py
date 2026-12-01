def parse(data: str) -> list[str]:
    return data.splitlines()


def part1(data: str) -> int:
    return 0


def part2(data: str) -> int:
    return 0


def main(part: int = 1) -> int:
    with open("YYYY/data/dayDD.txt") as f:
        data = f.read()
    if part == 1:
        return part1(data)
    else:
        return part2(data)


if __name__ == "__main__":
    data = """"""

    assert part1(data) == 0

    print(main())

    assert part2(data) == 0

    print(main(part=2))
