import math
from typing import NamedTuple

from utils import get_and_cache_input


class Node(NamedTuple):
    id: int
    linked_nodes: set[int]


def build_graph(problem_input: list[str]) -> dict[int, Node]:
    nodes: dict[int, Node] = {}

    for line in problem_input:
        _id, links = line.split("-")
        id = int(_id)

        if id not in nodes:
            nodes[id] = Node(id, set())

        for _linked_id in links.split(","):
            linked_id = int(_linked_id)
            nodes[id].linked_nodes.add(linked_id)
            if linked_id not in nodes:
                nodes[linked_id] = Node(linked_id, set())
            nodes[linked_id].linked_nodes.add(id)

    return nodes


def bfs(nodes: dict[int, Node], starting_node: int, target_steps: int) -> set[int]:
    destination_nodes: set[int] = set()

    working_nodes: list[tuple[Node, int]] = [(nodes[starting_node], 0)]
    processed: set[int] = {starting_node}
    while len(working_nodes) > 0:
        current, steps = working_nodes.pop(0)

        if steps == target_steps:
            destination_nodes.add(current.id)
        else:
            for linked in current.linked_nodes:
                if linked not in processed:
                    working_nodes.append((nodes[linked], steps + 1))
                    processed.add(linked)

    return destination_nodes


def part_one(problem_input: list[str]) -> int:
    nodes = build_graph(problem_input)
    distance = int(math.sqrt(len(nodes))) - 1

    corner_node_ids = [node.id for node in nodes.values() if len(node.linked_nodes) == 2]

    corner_1 = corner_node_ids[0]
    diagonal_nodes_1 = bfs(nodes, corner_1, distance)

    corner_2 = next(node_id for node_id in corner_node_ids if node_id in diagonal_nodes_1)
    diagonal_nodes_2 = bfs(nodes, corner_2, distance)

    center_nodes = diagonal_nodes_1.intersection(diagonal_nodes_2)
    assert len(center_nodes) == 1
    center_node = center_nodes.pop()

    return center_node


def part_two(problem_input: list[str]) -> int:
    return 0


if __name__ == "__main__":
    problem_input = get_and_cache_input(__file__)

    print("Part One: ", part_one(problem_input))
    print("Part Two: ", part_two(problem_input))
