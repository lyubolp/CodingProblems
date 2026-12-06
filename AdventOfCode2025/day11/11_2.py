import sys


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


def parse_input(lines: list[str]) -> dict[str, list[str]]:
    return dict(parse_line(line) for line in lines)


def parse_line(line: str) -> tuple[str, list[str]]:
    items = line.split(":")

    return items[0], items[1].split()


def dfs(adj_list: dict[str, list[str]]) -> int:
    paths = set()

    start = "svr"
    end = "out"

    stack = [(start, "")]

    while len(stack) > 0:
        current_node, current_path = stack.pop()

        if current_node == end:
            paths.add(current_path)

        if current_node not in adj_list:
            continue

        for neighbor in adj_list[current_node]:
            stack.append((neighbor, current_path + current_node))

    valid_paths = [path for path in paths if "dac" in path and "fft" in path]
    return len(valid_paths)


if __name__ == "__main__":
    lines = read_input()

    adj_list = parse_input(lines)

    result = dfs(adj_list)

    print(result)
