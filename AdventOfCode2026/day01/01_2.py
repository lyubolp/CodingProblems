import sys

from collections import Counter
from functools import reduce


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


if __name__ == "__main__":
    lines = read_input()

    ids = Counter(int(line) for line in lines)
    least_common = [item for item, _ in sorted(ids.items(), key=lambda x: x[1])[:3]]
    result = reduce(lambda x, y: x * y, least_common, 1)
    print(result)
