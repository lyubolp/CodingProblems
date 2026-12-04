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

    seen = set()
    for top_left, top_right in product(trees, trees):
        if top_left == top_right:
            continue

        diff_x = top_left.x - top_right.x
        diff_y = top_right.y - top_left.y

        bottom_left = Point(top_left.x + diff_y, top_left.y + diff_x)
        bottom_right = Point(top_right.x + diff_y, top_right.y + diff_x)

        if bottom_left in trees and bottom_right in trees:
            if frozenset([top_left, top_right, bottom_left, bottom_right]) in seen:
                continue
            seen.add(frozenset([top_left, top_right, bottom_left, bottom_right]))
            result += 1

    print(result)
