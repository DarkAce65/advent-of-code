from collections import Counter

from utils import get_and_cache_input


def part_one(problem_input: list[str]) -> int:
    c = Counter(map(int, problem_input))
    most_common = c.most_common(3)
    return most_common[0][0] * most_common[1][0] * most_common[2][0]


def part_two(problem_input: list[str]) -> int:
    c = Counter(map(int, problem_input))
    least_common = c.most_common()[:-4:-1]
    return least_common[0][0] * least_common[1][0] * least_common[2][0]


if __name__ == "__main__":
    problem_input = get_and_cache_input(__file__)

    print("Part One: ", part_one(problem_input))
    print("Part Two: ", part_two(problem_input))
