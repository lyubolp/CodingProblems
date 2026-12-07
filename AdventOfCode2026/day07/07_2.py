import sys


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


def parse_instructions(lines: list[str]):
    result = {}
    for line in lines:
        parts = line.split()
        name = parts[0]

        if parts[2] == "at":
            coordinates = parts[3].split(",")
            result[name] = int(coordinates[0]), int(coordinates[1])
        elif parts[3] == "from":
            coordinates = parts[2].split(",")
            result[name] = int(coordinates[0]), int(coordinates[1]), parts[-1]
        elif parts[2] == "between":
            result[name] = None, None, parts[3], parts[-1]

    return result


def evaluate(instructions):
    unparsed = ["SGVMND"]
    values = {}

    while len(unparsed) > 0:
        name = unparsed.pop()
        instruction = instructions[name]

        if name in values:
            continue

        # print(f"{name} {instructions[name]}, {values=}")
        if len(instruction) == 2:
            values[name] = instruction
        else:
            dependencies = instruction[2:]

            if all(dependency in values for dependency in dependencies):
                if len(dependencies) == 1:
                    values[name] = (
                        values[dependencies[0]][0] + instruction[0],
                        values[dependencies[0]][1] + instruction[1],
                    )
                elif len(dependencies) == 2:
                    values[name] = (
                        (values[dependencies[0]][0] + values[dependencies[1]][0]) / 2,
                        (values[dependencies[0]][1] + values[dependencies[1]][1]) / 2,
                    )
            else:
                unparsed.append(name)
                unparsed += list(dependencies)

    return values["SGVMND"]


if __name__ == "__main__":
    lines = read_input()
    instructions = parse_instructions(lines)

    result = evaluate(instructions)
    print(result)
