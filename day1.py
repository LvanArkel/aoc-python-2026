import time
from collections import defaultdict
from typing import List


def parse(contents: str) -> List[int]:
    return [int(line) for line in contents.splitlines()]


def part1(parsed: List[int]) -> int:
    contents = defaultdict(int)
    for item in parsed:
        contents[item] += 1
    items = contents.items()
    factors = map(
        lambda x: x[0],
        sorted(
            items,
            key=lambda x: x[1],
            reverse=True
        )
    )
    return next(factors) * next(factors) * next(factors)


def part2(parsed):
    contents = defaultdict(int)
    for item in parsed:
        contents[item] += 1
    items = contents.items()
    factors = map(
        lambda x: x[0],
        sorted(
            items,
            key=lambda x: x[1],
        )
    )
    return next(factors) * next(factors) * next(factors)

test_input = """57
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
test_parsed = parse(test_input)

def test_part1():
    result = part1(test_parsed)
    assert result == 186276, result

def test_part2():
    result = part2(test_parsed)
    assert result == 193050, result

filename = "day1.txt"
if __name__ == '__main__':
    with open(f"inputs/{filename}", "r") as f:
        contents = f.read()
    parse_start = time.time()
    parsed = parse(contents)
    parse_end = time.time()
    print(f"Parsing took {parse_end - parse_start} seconds")

    test_part1()
    print("Passed tests for part 1")
    part1_start = time.time()
    print("Part 1:", part1(parsed))
    part1_end = time.time()
    print(f"Part 1 took {part1_end - part1_start} seconds")

    test_part2()
    print("Passed tests for part 2")
    part2_start = time.time()
    print("Part 2:", part2(parsed))
    part2_end = time.time()
    print(f"Part 2 took {part2_end - part2_start} seconds")
