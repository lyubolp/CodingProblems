import sys
from collections import Counter

# r, o, y, g, b v


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


def find_shortest_pattern(line: str) -> str:
    stack: list[tuple[str, str]] = []

    if line[0] != "?":
        stack.append((line[0], line[1:]))
    else:
        for l in ["r", "o", "y", "g", "b", "v"]:
            stack.append((l, line[1:]))

    while len(stack) > 0:
        current_pattern, word_left = stack.pop(0)

        against = word_left[: len(current_pattern)]
        print(f"{current_pattern=}, {against=} {word_left=}")

        if word_left == "":
            return current_pattern

        if len(word_left) < len(current_pattern) and current_pattern.startswith(word_left):
            return current_pattern

        if against[0] == "?":
            for l in ["r", "o", "y", "g", "b", "v"]:
                stack.append((current_pattern + l, word_left[1:]))
            continue
        elif current_pattern != against:
            stack.append((current_pattern + against[0], word_left[1:]))
        else:
            stack.append((current_pattern, word_left[len(current_pattern) :]))


if __name__ == "__main__":
    lines = read_input()

    # for line in lines:
    #     pattern = find_shortest_pattern(line)
    #     print(f"{line}: {pattern} {len(pattern)}")

    line = lines[2]
    pattern = find_shortest_pattern(line)
    print(f"{line}: {pattern} {len(pattern)}")

    # print(sum(len(find_shortest_pattern(line)) for line in lines))
