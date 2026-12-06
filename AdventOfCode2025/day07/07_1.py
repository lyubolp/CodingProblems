import sys

from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


def parse_splitters(lines: list[str]) -> set[Point]:
    return set(Point(x, y) for x, row in enumerate(lines) for y, item in enumerate(row) if item == "^")


def parse_start(lines: list[str]) -> Point:
    for x, row in enumerate(lines):
        for y, item in enumerate(row):
            if item == "S":
                return Point(x, y)

    return Point(-1, -1)


def draw(start: Point, end: Point, splitters: set[Point], rays: set[Point]):
    for i in range(end.x):
        for j in range(end.y):
            current = Point(i, j)

            if current == start:
                print("S", end="")
            elif current in splitters:
                print("^", end="")
            elif current in rays:
                print("|", end="")
            else:
                print(".", end="")
        print("")


def offset_beam(beam: Point) -> Point:
    return Point(beam.x + 1, beam.y)


def split_beam(beam: Point) -> list[Point]:
    return [Point(beam.x, beam.y - 1), Point(beam.x, beam.y + 1)]


def is_beam_outside(beam: Point, end: Point) -> bool:
    return beam.x >= end.x


if __name__ == "__main__":
    lines = read_input()

    start = parse_start(lines)
    end = Point(len(lines), len(lines[0]))

    splitters = parse_splitters(lines)

    beams = [offset_beam(start)]

    drawing_beams = set(beams)

    splits_hit = set()
    while len(beams) > 0:
        current_beam = beams.pop(0)

        if is_beam_outside(current_beam, end):
            continue

        if current_beam in splitters:
            new_beams = split_beam(current_beam)
            splits_hit.add(current_beam)
        else:
            new_beams = [offset_beam(current_beam)]

        for new_beam in new_beams:
            drawing_beams.add(new_beam)
            beams.append(new_beam)

        # draw(start, end, splitters, drawing_beams)

    print(len(splits_hit))
