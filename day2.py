import itertools
import time

import utils

seq = "roygbv"
order = {seq[i]: i for i in range(len(seq))}

def parse(contents: str):
    return contents.strip()

def part1(parsed):
    steps = 0
    current = 0
    for c in parsed:
        i = order[c]
        d = (i - current) % 6
        if d == 0:
            d = 6
        steps += d
        current = i
    return steps

def part2(parsed):
    items = list(utils.count(parsed).items())
    max_dist = 0
    for seq in itertools.permutations(items):
        string = "".join([c * i for c, i in seq])
        max_dist = max(max_dist, part1(string))
    return max_dist

test_input = [
    "obbvb",
    "roygbv",
    "vbgyor",
    "vvvvvv",
]
test_parsed = [parse(x) for x in test_input]

def test_part1():
    assert part1(test_parsed[0]) == 16
    assert part1(test_parsed[1]) == 11
    assert part1(test_parsed[2]) == 30
    assert part1(test_parsed[3]) == 35

def test_part2():
    assert part2("rybryb") == 32
    assert part2("vrvbvg") == 33
    assert part2("groovyyoyo") == 55
    assert part2("roygbvroygbvroygbv") == 103


filename = "day2.txt"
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
