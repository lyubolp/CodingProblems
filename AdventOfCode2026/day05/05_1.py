import functools
import operator
import sys
from itertools import product


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


def calculate_value(instructions: tuple[str, ...]):
    pass


def parse_instruction(display: int, instruction: str):
    instruction = instruction[1:-1]

    # [A], [*A], [/A], [A->B], [oct], [bksp]
    if instruction[0] == "*":
        return display * int(instruction[1])
    elif instruction[0] == "/":
        return display // int(instruction[1])
    elif instruction == "oct":
        return int(oct(display).split("o")[1])
    elif instruction == "bksp":
        s = str(display)
        return int(s[:-1]) if len(s) > 1 else 0
    elif len(instruction) == 4 and instruction[1:3] == "->":
        s = str(display)
        return int(s.replace(instruction[0], instruction[3]))
    else:
        s = str(display)
        return int(s + str(instruction[0]))


if __name__ == "__main__":
    lines = read_input()
    instructions = lines[0].split()

    all_combinations = functools.reduce(operator.iadd, (list(product(instructions, repeat=i)) for i in range(1, 4)), [])

    numbers = set()
    for combinations in all_combinations:
        display = 0
        for combination in combinations:
            display = parse_instruction(display, combination)

        # print(f"{combinations} -> {display}")

        numbers.add(display)

    print(sum(numbers))
