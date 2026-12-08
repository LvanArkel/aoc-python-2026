import re
import time
from collections import defaultdict
from dataclasses import dataclass
from typing import Tuple, Dict

class IsAt:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"IsAt({self.x},{self.y})"

class IsFrom:
    def __init__(self, src: str, x: int, y: int) -> None:
        self.src = src
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"IsFrom({self.src},{self.x},{self.y})"

    def __eq__(self, value: object, /) -> bool:
        if isinstance(value, IsFrom):
            return self.x == value.x and self.y == value.y and self.src == value.src
        return False

class IsBetween:
    def __init__(self, src: str, dst: str) -> None:
        self.src = src
        self.dst = dst

    def __repr__(self) -> str:
        return f"IsBetween({self.src},{self.dst})"

# Symbol is next to if S <-> A <-> B
class IsNextTo:
    def __init__(self, a: str, b: str) -> None:
        self.a = a
        self.b = b

    def __repr__(self) -> str:
        return f"IsNextTo({self.a},{self.b})"

pat_at = re.compile(r"(\w+) is at (\d+),(\d+)")
pat_from = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
pat_between = re.compile(r"(\w+) is between (\w+) and (\w+)")

def parse(contents: str):
    result = defaultdict(list)
    for line in contents.splitlines():
        if match_at := pat_at.match(line):
            symbol = match_at.group(1)
            x = int(match_at.group(2))
            y = int(match_at.group(3))
            result[symbol].append(IsAt(x, y))
        elif match_from := pat_from.match(line):
            symbol = match_from.group(1)
            x = int(match_from.group(2))
            y = int(match_from.group(3))
            src = match_from.group(4)
            result[symbol].append(IsFrom(src, x, y))
        elif match_between := pat_between.match(line):
            symbol = match_between.group(1)
            src = match_between.group(2)
            dst = match_between.group(3)
            result[symbol].append(IsBetween(src, dst))
        else:
            raise ValueError(f"Unknown line {line}")
    return result

def find_coordinate(inputs, cache, symbol) -> Tuple[int, int]:
    if symbol in cache:
        return cache[symbol]
    direction = inputs[symbol][0]
    if isinstance(direction, IsAt):
        coord = (direction.x, direction.y)
    elif isinstance(direction, IsFrom):
        src = find_coordinate(inputs, cache, direction.src)
        coord = src[0] + direction.x, src[1] + direction.y
    elif isinstance(direction, IsBetween):
        src = find_coordinate(inputs, cache, direction.src)
        dst = find_coordinate(inputs, cache, direction.dst)
        coord = (src[0] + dst[0]) //2, (src[1] + dst[1]) //2
    else:
        raise ValueError(f"Unknown direction: {direction}")
    cache[symbol] = coord
    return coord

def part1(parsed):
    cache = dict()
    coord = find_coordinate(parsed, cache, "SHOVEL")
    return f"{coord[0]},{coord[1]}"

def try_resolve_locs(cache, symbol, locs) -> bool:
    for loc in locs:
        if isinstance(loc, IsAt):
            cache[symbol] = loc.x, loc.y
            return True
        elif isinstance(loc, IsFrom):
            if loc.src in cache:
                src_coord = cache[loc.src]
                cache[symbol] = src_coord[0] + loc.x, src_coord[1] + loc.y
                return True
        elif isinstance(loc, IsBetween):
            if loc.src in cache and loc.dst in cache:
                src_coord = cache[loc.src]
                dst_coord = cache[loc.dst]
                cache[symbol] = (src_coord[0] + dst_coord[0]) / 2, (src_coord[1] + dst_coord[1]) / 2
                return True
        elif isinstance(loc, IsNextTo):
            if loc.a in cache and loc.b in cache:
                a_coord = cache[loc.a]
                b_coord = cache[loc.b]
                dx = a_coord[0] - b_coord[0]
                dy = a_coord[1] - b_coord[1]
                cache[symbol] = (a_coord[0] + dx, a_coord[1] + dy)
                return True

    return False

def part2(parsed):
    to_find = "X"
    cache = dict()

    all_directions = defaultdict(list)
    for symbol, directions in parsed.items():
        all_directions[symbol].extend(directions)
        # Reverse isfrom
        for d in directions:
            if isinstance(d, IsFrom):
                all_directions[d.src].append(IsFrom(symbol, -d.x, -d.y))

    # Merge states with isFrom:
    to_merge = []
    for symbol, directions in all_directions.items():
        is_froms = [d for d in directions if isinstance(d, IsFrom)]
        if len(is_froms) == 0:
            continue
        for other_symbol, other_directions in parsed.items():
            if other_symbol == symbol:
                continue
            other_is_froms = [d for d in other_directions if isinstance(d, IsFrom)]
            if len(other_is_froms) == 0:
                continue
            if any(i in other_is_froms for i in is_froms):
                to_merge.append((symbol, other_symbol))
    print(to_merge)

    for pair in to_merge:
        a = pair[0]
        b = pair[1]
        dir_a = all_directions[a]
        dir_b = all_directions[b]
        pass

    coord = cache[to_find]
    return f"{coord[0]},{coord[1]}"

test_input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
test_parsed = parse(test_input)

def test_part1():
    result = part1(test_parsed)
    assert result == "10185,13797", result

def test_part2():
    result = part2(test_parsed)
    assert result == None, result

filename = "day7.txt"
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

    # test_part2()
    # print("Passed tests for part 2")
    part2_start = time.time()
    print("Part 2:", part2(parsed))
    part2_end = time.time()
    print(f"Part 2 took {part2_end - part2_start} seconds")
