import heapq
from typing import Dict, List, Optional, Tuple


class GraphPathFinder:
    """Finds shortest weighted paths in a directed graph using Dijkstra's algorithm."""

    def __init__(self) -> None:
        self.adjacency: Dict[str, List[Tuple[str, float]]] = {}

    def add_edge(self, source: str, target: str, weight: float) -> None:
        if weight < 0:
            raise ValueError("Edge weight must be non-negative for Dijkstra's algorithm.")
        self.adjacency.setdefault(source, []).append((target, float(weight)))
        self.adjacency.setdefault(target, [])

    def shortest_path(
        self, start: str, goal: str
    ) -> Tuple[Optional[float], List[str]]:
        if start not in self.adjacency or goal not in self.adjacency:
            return None, []

        distances: Dict[str, float] = {node: float("inf") for node in self.adjacency}
        previous: Dict[str, Optional[str]] = {node: None for node in self.adjacency}
        distances[start] = 0.0

        priority_queue: List[Tuple[float, str]] = [(0.0, start)]

        while priority_queue:
            current_dist, current_node = heapq.heappop(priority_queue)

            if current_node == goal:
                break

            if current_dist > distances[current_node]:
                continue

            for neighbor, weight in self.adjacency[current_node]:
                new_dist = current_dist + weight
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = current_node
                    heapq.heappush(priority_queue, (new_dist, neighbor))

        if distances[goal] == float("inf"):
            return None, []

        path: List[str] = []
        step: Optional[str] = goal
        while step is not None:
            path.append(step)
            step = previous[step]
        path.reverse()

        return distances[goal], path


if __name__ == "__main__":
    graph = GraphPathFinder()
    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("C", "B", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 8)

    cost, route = graph.shortest_path("A", "D")
    print(f"Shortest cost: {cost}, Path: {' -> '.join(route)}")
