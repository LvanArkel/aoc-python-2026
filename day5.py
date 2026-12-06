import time
from unittest import case


def parse(contents: str):
    res = []
    for seg in contents.split(" "):
        seg = seg[1:-1]
        if seg == "oct":
            res.append(("oct",))
        elif seg == "bksp":
            res.append(("bksp",))
        elif seg[0] == "*":
            res.append(("mult", int(seg[1:])))
        elif seg[0] == "/":
            res.append(("div", int(seg[1:])))
        elif "->" in seg:
            res.append(("repl", seg[0], seg[-1]))
        else:
            res.append(("append", int(seg)))
    return res

def update_num(val, key) -> int:
    match key[0]:
        case "append":
            return val * 10 + key[1]
        case "mult":
            return val * key[1]
        case "div":
            return val // key[1]
        case "repl":
            return int(str(val).replace(key[1], key[2]))
        case "oct":
            return int(oct(val)[2:])
        case "bksp":
            return val // 10



def part1(parsed):
    res = set()
    for a in parsed:
        val_a = update_num(0, a)
        for b in parsed:
            val_b = update_num(val_a, b)
            for c in parsed:
                res.add(update_num(val_b, c))
    return sum(res)

def part2(parsed):
    visited = set()
    frontier = [0]
    while len(frontier) > 0:
        current = frontier.pop(0)
        if current in visited:
            continue
        visited.add(current)
        for op in parsed:
            new_val = update_num(current, op)
            if new_val <= 9999:
                frontier.append(new_val)
    return sum(visited)


test_input = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
test_parsed = parse(test_input)

def test_part1():
    result = part1(test_parsed)
    assert result == 4268, result

def test_part2():
    result = part2(test_parsed)
    assert result == 35332647, result

filename = "day5.txt"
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
