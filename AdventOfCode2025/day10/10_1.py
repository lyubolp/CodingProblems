import sys


def read_input() -> list[str]:
    return [line.strip() for line in sys.stdin]


def parse_line(line: str) -> tuple[list[bool], list[list[int]], list[int]]:
    parts = line.split()

    lights = parse_lights(parts[0])
    buttons = parse_buttons(parts[1:-1])

    joltage = parse_joltage(parts[-1])

    return lights, buttons, joltage


def parse_buttons(raw_buttons: list[str]) -> list[list[int]]:
    result = [parse_button(raw_button) for raw_button in raw_buttons]

    return result


def parse_button(raw_button: str) -> list[int]:
    result = [int(item) for item in raw_button[1:-1].split(",")]

    return result


def parse_joltage(raw_joltage: str) -> list[int]:
    return [int(item) for item in raw_joltage[1:-1].split(",")]


def parse_lights(lights: str) -> list[bool]:
    return [light == "#" for light in lights[1:-1]]


def toggle_lights(target_lights: list[bool], buttons: list[list[int]]) -> int:
    start = [False] * len(target_lights)

    queue = []
    for buttons_to_press in buttons:
        new_lights = toggle_light(start, buttons_to_press)
        queue.append((new_lights, 1, buttons_to_press))

    while len(queue) > 0:
        current_lights, presses, previous_buttons = queue.pop(0)

        # if current_lights == start:
        #     continue

        if current_lights == target_lights:
            return presses

        for buttons_to_press in buttons:
            if buttons_to_press == previous_buttons:
                continue
            new_lights = toggle_light(current_lights, buttons_to_press)
            queue.append((new_lights, presses + 1, buttons_to_press))

    return -1


def toggle_light(lights: list[bool], buttons: list[int]) -> list[bool]:
    new_lights = lights[:]
    for button in buttons:
        new_lights[button] = not new_lights[button]

    return new_lights


if __name__ == "__main__":
    lines = read_input()

    parsed_lines = [parse_line(line) for line in lines]

    result = 0
    for i, (lights, buttons, _) in enumerate(parsed_lines):
        result += toggle_lights(lights, buttons)

    print(result)
