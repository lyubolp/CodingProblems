import sys
from collections import namedtuple
from itertools import product

Point = namedtuple("Point", ["x", "y"])


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


def get_coordinates(lines: list[str]) -> set[Point]:
    trees = set()
    for i, row in enumerate(lines):
        for j, cell in enumerate(row):
            if cell == "#":
                trees.add(Point(i, j))

    return trees


def offset_point(point: Point, offset: Point) -> Point:
    return Point(point.x + offset.x, point.y + offset.y)


def is_square_valid(top_left: Point, bottom_right: Point, trees: set[Point]) -> bool:
    top_right = Point(top_left.x, bottom_right.y)
    bottom_left = Point(bottom_right.x, top_left.y)

    return top_right in trees and bottom_left in trees


if __name__ == "__main__":
    lines = read_input()
    trees = get_coordinates(lines)

    l = len(lines)
    result = 0

    for i, j in product(range(l), range(l)):
        p = Point(i, j)
        if p not in trees:
            continue

        for offset in range(l - max(i, j)):
            candidate = offset_point(p, Point(offset, offset))

            if p == candidate:
                continue

            if candidate in trees and is_square_valid(p, candidate, trees):
                # print(p, candidate)
                result += 1

    print(result)
