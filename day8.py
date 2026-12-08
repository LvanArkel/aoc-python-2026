import math

from tqdm import tqdm
import time

class Day8Input:
    def __init__(self, seed: str, start: int, length: int):
        self.seed = seed
        self.start = start
        self.length = length

def get_n_cycle(i: int) -> int:
    d = 1 + 8*i
    return math.ceil((-1 + math.sqrt(d)) / 2)

def get_n_rest(i: int, n) -> int:
    return i - n*(n-1)//2

def get_next_step(i, seed: str) -> int:
    in_cycle = i - len(seed)
    n_cycle = get_n_cycle(in_cycle)
    rest = get_n_rest(in_cycle, n_cycle)
    return n_cycle * 2 - rest

def find_password(input: Day8Input) -> str:
    result = ""
    for i in range(input.length):
        current = input.start + i
        while current > len(input.seed):
            current = get_next_step(current, input.seed)
        result += input.seed[current-1]
    return result


def part1(parsed: Day8Input) -> str:
    return find_password(parsed)

def part2(parsed):
    input = Day8Input(
        seed=parsed.seed,
        start=parsed.start+100000000000000,
        length=parsed.length
    )
    return find_password(input)

test_parsed = Day8Input(seed="abcde", start=60, length=8)

def test_part1():
    result = part1(test_parsed)
    assert result == "dceacbed", result

def test_part2():
    result = part2(test_parsed)
    assert result == "edebcaac", result

filename = "day0.txt"
if __name__ == '__main__':
    parsed = Day8Input(seed="qkftmdcw", start=1485, length=16)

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
