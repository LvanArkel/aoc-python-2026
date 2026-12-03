import time


def parse(contents: str):
    cells = []
    lines = contents.strip().splitlines()
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == "#":
                cells.append((x, y))
    return cells

def part1(parsed):
    res = 0
    for i, cell in enumerate(parsed):
        for other in parsed[i+1:]:
            if other[0] == cell[0]:
                height = other[1] - cell[1]
                if (cell[0] + height, cell[1]) in parsed and (cell[0] + height, cell[1] + height) in parsed:
                    res += 1
    return res

def part2(parsed):
    found = set()
    for i, cell in enumerate(parsed):
        for other in parsed[i+1:]:
            dx = other[0] - cell[0]
            dy = other[1] - cell[1]
            third = (cell[0] + dy, cell[1] - dx)
            fourth = (other[0] + dy, other[1] - dx)
            if third in parsed and fourth in parsed:
                found.add(tuple(sorted((cell, other, third, fourth))))
    return len(found)

test_input = """"""
test_parsed = parse(test_input)

def test_part1():
    assert part1(parse(""".##..
.##.#
.....
#.##.
..##.""")) == 2
    assert part1(parse("""#.#.#
.....
#.#.#
.....
#.#.#""")) == 5
    assert part1(parse("""#####
#####
#####
#####
#####""")) == 30


def test_part2():
    res = part2(parse("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""))
    assert res == 6, res
    assert part2(parse("""#######
#######
#######
#######
#######
#######
#######""")) == 196

filename = "day3.txt"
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
