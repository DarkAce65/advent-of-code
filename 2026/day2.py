from utils import get_and_cache_input

indexes = {v: k for k, v in enumerate("roygbv")}


def distance_to_next(current: str, target: str) -> int:
    steps = indexes[target] - indexes[current]
    return steps if steps > 0 else steps + 6


def part_one(problem_input: list[str]) -> int:
    current = "r"
    steps = 0
    for c in problem_input[0]:
        steps += distance_to_next(current, c)
        current = c
    return steps


def part_two(problem_input: list[str]) -> int:
    order = {v: k for k, v in enumerate("rvbgyo")}

    current = "r"
    steps = 0
    for c in sorted(problem_input[0], key=lambda v: order[v]):
        steps += distance_to_next(current, c)
        current = c
    return steps


if __name__ == "__main__":
    problem_input = get_and_cache_input(__file__)

    print("Part One: ", part_one(problem_input))
    print("Part Two: ", part_two(problem_input))
