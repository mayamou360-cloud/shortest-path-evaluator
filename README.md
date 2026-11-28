# Shortest Path Evaluator

A clean Python implementation of Dijkstra's shortest-path algorithm with path reconstruction, input validation for edge weights, and unit tests.

## Features
- **Shortest Path & Cost Calculation:** Computes minimum cumulative weight and exact node sequence from start to goal.
- **Unreachable & Missing Node Handling:** Safely returns `(None, [])` when no path exists or a node is absent.
- **Input Validation:** Rejects negative edge weights with a `ValueError`.
- **Unit Test Coverage:** Includes automated tests in `test_pathfinder.py`.

## Project Structure
- `pathfinder.py` — `GraphPathFinder` class and sample execution block.
- `test_pathfinder.py` — Unit tests covering optimal paths, unreachable nodes, and invalid weights.
- `LICENSE` — MIT License.

## Usage
```python
from pathfinder import GraphPathFinder

graph = GraphPathFinder()
graph.add_edge("A", "B", 4)
graph.add_edge("A", "C", 2)
graph.add_edge("C", "B", 1)
graph.add_edge("B", "D", 5)

cost, route = graph.shortest_path("A", "D")
print(cost, route)
