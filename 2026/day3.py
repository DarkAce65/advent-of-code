from utils import get_and_cache_input

Position = tuple[int, int]


def part_one(problem_input: list[str]) -> int:
    tree_row_candidates: dict[Position, set[Position]] = {}
    for r, row in enumerate(problem_input):
        row_trees: set[Position] = set()
        for c, cell in enumerate(row):
            if cell == "#":
                for pos in row_trees:
                    tree_row_candidates[pos].add((r, c))
                tree_row_candidates[(r, c)] = set()
                row_trees.add((r, c))

    squares = 0
    for position, candidates in tree_row_candidates.items():
        if len(candidates) == 0:
            continue
        for top_right in candidates:
            if (
                position[0] + position[1] - top_right[1],
                position[1],
            ) in tree_row_candidates and (
                position[0] + position[1] - top_right[1],
                top_right[1],
            ) in tree_row_candidates:
                squares += 1

    return squares


def part_two(problem_input: list[str]) -> int:
    trees: set[Position] = set()
    for r, row in enumerate(problem_input):
        for c, cell in enumerate(row):
            if cell == "#":
                trees.add((r, c))

    squares: set[tuple[Position, Position, Position, Position]] = set()
    to_process = list(trees)
    while len(to_process) > 1:
        c1 = to_process.pop()
        for c2 in to_process:
            a = c2[0] - c1[0]
            b = c2[1] - c1[1]
            c3 = (c1[0] + b, c1[1] - a)
            c4 = (c3[0] + a, c3[1] + b)
            if c3 in trees and c4 in trees:
                nc1, nc2, nc3, nc4 = sorted([c1, c2, c3, c4])
                squares.add((nc1, nc2, nc3, nc4))

    return len(squares)


if __name__ == "__main__":
    problem_input = get_and_cache_input(__file__)

    print("Part One: ", part_one(problem_input))
    print("Part Two: ", part_two(problem_input))
