import time
from typing import List, Optional


def parse(contents: str) -> List[str]:
    return contents.splitlines()

def find_cycle(characters: str) -> int:
    for length in range(1, len(characters)):
        for i in range(length):
            chosen = None
            legal = True
            for c in range(i, len(characters), length):
                ch = characters[c]
                if ch == "?":
                    continue
                if chosen is None:
                    chosen = ch
                else:
                    if chosen != ch:
                        legal = False
                        break
            if not legal:
                break
            # selection = [characters[c] for c in range(i, len(characters), length) if characters[c] != "?"]
            # if len(set(selection)) > 1:
            #     break
        else:
            return length

    return len(characters)

def part1(parsed):
    return sum(map(find_cycle, parsed))

def part2(parsed):
    return find_cycle("".join(parsed))

test_input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
test_parsed = parse(test_input)

def test_part1():
    result = part1(test_parsed)
    assert result == 16, result

def test_part2():
    parsed = parse("""rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""")
    result = part2(parsed)
    assert result == 16, result

filename = "day4.txt"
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
