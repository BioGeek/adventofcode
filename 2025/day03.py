from itertools import combinations


def joltage(bank):
    largest = 0
    for i in range(len(bank)):
        for j in range(i + 1, len(bank)):
            if i != j and i < j:
                largest = max(largest, int(bank[i] + bank[j]))
    return largest


def static_friction(bank):
    largest = 0
    for combination in combinations(bank, 12):
        largest = max(largest, int("".join(combination)))
    return largest


def main(part=1):
    with open("2025/data/day03.txt") as f:
        ratings = f.read()
    if part == 1:
        return sum(joltage(bank) for bank in ratings.splitlines())
    return sum(static_friction(bank) for bank in ratings.splitlines())


if __name__ == "__main__":
    ratings = """987654321111111
811111111111119
234234234234278
818181911112111"""

    assert [joltage(bank) for bank in ratings.splitlines()] == [98, 89, 78, 92]

    print(main())

    assert [static_friction(bank) for bank in ratings.splitlines()] == [
        987654321111,
        811111111119,
        434234234278,
        888911112111,
    ]

    print(main(part=2))
