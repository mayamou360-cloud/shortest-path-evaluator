import unittest
from pathfinder import GraphPathFinder


class TestGraphPathFinder(unittest.TestCase):
    def setUp(self) -> None:
        self.graph = GraphPathFinder()
        self.graph.add_edge("A", "B", 4)
        self.graph.add_edge("A", "C", 2)
        self.graph.add_edge("C", "B", 1)
        self.graph.add_edge("B", "D", 5)
        self.graph.add_edge("C", "D", 8)

    def test_shortest_path_and_cost(self) -> None:
        cost, route = self.graph.shortest_path("A", "D")
        self.assertEqual(cost, 8.0)
        self.assertEqual(route, ["A", "C", "B", "D"])

    def test_unreachable_node(self) -> None:
        self.graph.add_edge("X", "Y", 3)
        cost, route = self.graph.shortest_path("A", "Y")
        self.assertIsNone(cost)
        self.assertEqual(route, [])

    def test_negative_weight_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.graph.add_edge("A", "B", -2)


if __name__ == "__main__":
    unittest.main()
