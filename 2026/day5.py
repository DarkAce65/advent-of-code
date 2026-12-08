import re
from typing import Literal, NamedTuple, cast

from utils import get_and_cache_input


class NullaryButton(NamedTuple):
    type: Literal["oct", "bksp"]


class UnaryButton(NamedTuple):
    type: Literal["append", "multiply", "divide"]
    value: int


class BinaryButton(NamedTuple):
    type: Literal["replace"]
    value: int
    value2: int


Button = NullaryButton | UnaryButton | BinaryButton


def append(input: int, value: int) -> int:
    if input == 0:
        return value
    return input * 10 + value


def multiply(input: int, value: int) -> int:
    return input * value


def divide(input: int, value: int) -> int:
    return input // value


def replace(input: int, old: str, new: str) -> int:
    return int(f"{input}".replace(old, new))


def bksp(input: int) -> int:
    return input // 10


def operate(input: int, button: Button) -> int:
    if button.type == "append":
        return append(input, button.value)
    elif button.type == "multiply":
        return multiply(input, button.value)
    elif button.type == "divide":
        return divide(input, button.value)
    elif button.type == "replace":
        return replace(input, f"{button.value}", f"{button.value2}")
    elif button.type == "oct":
        return int(format(input, "o"))
    elif button.type == "bksp":
        return bksp(input)
    raise ValueError("Unhandled button")


def parse_buttons(input: str) -> list[Button]:
    buttons: list[Button] = []
    for button in cast(list[str], re.findall(r"\[(.*?)\]", input)):
        if button == "bksp":
            buttons.append(NullaryButton("bksp"))
        elif button == "oct":
            buttons.append(NullaryButton("oct"))
        elif "->" in button:
            old, new = button.split("->", 2)
            buttons.append(BinaryButton("replace", int(old), int(new)))
        elif button.startswith("*"):
            buttons.append(UnaryButton("multiply", int(button[1:])))
        elif button.startswith("/"):
            buttons.append(UnaryButton("divide", int(button[1:])))
        else:
            buttons.append(UnaryButton("append", int(button)))
    return buttons


def part_one(problem_input: list[str]) -> int:
    buttons = parse_buttons(problem_input[0])

    reachable_numbers: dict[int, int] = {}
    working_set: set[tuple[int, int]] = set()

    reachable_numbers[0] = 0
    working_set.add((0, 0))
    while len(working_set) > 0:
        value, steps = working_set.pop()
        for button in buttons:
            next_value = operate(value, button)
            if (
                next_value not in reachable_numbers
                or steps + 1 < reachable_numbers[next_value]
            ):
                reachable_numbers[next_value] = steps + 1
                if steps + 1 < 3:
                    working_set.add((next_value, steps + 1))

    return sum(reachable_numbers)


def part_two(problem_input: list[str]) -> int:
    buttons = parse_buttons(problem_input[0])

    reachable_numbers: dict[int, int] = {}
    working_set: set[tuple[int, int]] = set()

    reachable_numbers[0] = 0
    working_set.add((0, 0))
    while len(working_set) > 0:
        value, steps = working_set.pop()
        for button in buttons:
            next_value = operate(value, button)
            if next_value <= 9999 and (
                next_value not in reachable_numbers
                or steps + 1 < reachable_numbers[next_value]
            ):
                reachable_numbers[next_value] = steps + 1
                working_set.add((next_value, steps + 1))

    return sum(reachable_numbers)


if __name__ == "__main__":
    problem_input = get_and_cache_input(__file__)

    print("Part One: ", part_one(problem_input))
    print("Part Two: ", part_two(problem_input))
