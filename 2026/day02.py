def parse(document):
    return document.splitlines()


def part1(document):
    return 0


def part2(document):
    return 0


def main(part: int = 1) -> int:
    with open("2026/data/day02.txt") as f:
        document = f.read()
    if part == 1:
        return part1(document)
    else:
        return part2(document)


if __name__ == "__main__":
    document = """"""

    print(main())
    print(main(part=2))
