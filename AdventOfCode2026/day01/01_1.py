import sys

from collections import Counter
from functools import reduce


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


if __name__ == "__main__":
    lines = read_input()

    ids = Counter(int(line) for line in lines)
    result = reduce(lambda x, y: x * y, (item for item, _ in ids.most_common(3)), 1)
    print(result)
