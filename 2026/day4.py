from collections import defaultdict

from utils import get_and_cache_input


def generate_instructions_with_length(
    color_indexes: dict[str, set[int]], num_instructions: int
) -> str | None:
    if num_instructions == 0:
        return "*"

    instr_list = ["*"] * num_instructions
    for color, indexes in color_indexes.items():
        for index in indexes:
            i = index % num_instructions
            if instr_list[i] == "*":
                instr_list[i] = color
            elif instr_list[i] != color:
                return None

    return "".join(instr_list)


def generate_instructions(barcode: str) -> str:
    color_indexes = defaultdict(set)
    for index, c in enumerate(barcode):
        if c != "?":
            color_indexes[c].add(index)

    for num_instructions in range(len(color_indexes.keys()), len(barcode) + 1):
        instructions = generate_instructions_with_length(color_indexes, num_instructions)
        if instructions is not None:
            return instructions

    raise ValueError(f"Instructions could not be generated for {barcode}")


def part_one(problem_input: list[str]) -> int:
    return sum(len(generate_instructions(barcode)) for barcode in problem_input)


def part_two(problem_input: list[str]) -> int:
    return len(generate_instructions("".join(problem_input)))


if __name__ == "__main__":
    problem_input = get_and_cache_input(__file__)

    print("Part One: ", part_one(problem_input))
    print("Part Two: ", part_two(problem_input))
