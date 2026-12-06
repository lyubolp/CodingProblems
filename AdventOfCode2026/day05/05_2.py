import functools
import operator
import sys
from itertools import product


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


def parse_instruction(display: int, instruction: str):
    instruction = instruction[1:-1]

    # [A], [*A], [/A], [A->B], [oct], [bksp]
    if instruction[0] == "*":
        result = display * int(instruction[1])
        if result >= 10000:
            return display
        return result
    elif instruction[0] == "/":
        return display // int(instruction[1])
    elif instruction == "oct":
        result = int(oct(display).split("o")[1])

        if result >= 10000:
            return display
        return result
    elif instruction == "bksp":
        s = str(display)
        return int(s[:-1]) if len(s) > 1 else 0
    elif len(instruction) == 4 and instruction[1:3] == "->":
        s = str(display)
        return int(s.replace(instruction[0], instruction[3]))
    else:
        s = str(display)
        result = int(s + str(instruction[0]))
        if result >= 10000:
            return display
        return result


if __name__ == "__main__":
    lines = read_input()
    instructions = lines[0].split()

    stack = [(0, instruction) for instruction in instructions]
    seen = set()
    numbers = set()

    while len(stack) > 0:
        display, instruction = stack.pop()

        if (display, instruction) in seen:
            continue

        result = parse_instruction(display, instruction)

        seen.add((display, instruction))
        stack += [(result, instruction) for instruction in instructions]
        numbers.add(result)

    print(sum(numbers))
