import unittest

from src.graph import ResidualGraph
from src.min_cost_flow import min_cost_flow_bellman_ford, min_cost_flow_dijkstra


class MinCostFlowTests(unittest.TestCase):
    def setUp(self) -> None:
        self.graph = ResidualGraph(4)
        self.graph.add_edge(0, 1, 2, 1)
        self.graph.add_edge(0, 2, 1, 2)
        self.graph.add_edge(1, 2, 1, 0)
        self.graph.add_edge(1, 3, 1, 3)
        self.graph.add_edge(2, 3, 2, 1)

    def test_min_cost_flow_bellman_ford(self) -> None:
        cout, flot, _ = min_cost_flow_bellman_ford(self.graph, 0, 3, 2)
        self.assertEqual(flot, 2)
        self.assertEqual(cout, 5)

    def test_min_cost_flow_dijkstra(self) -> None:
        graph = ResidualGraph(4)
        graph.add_edge(0, 1, 2, 1)
        graph.add_edge(0, 2, 1, 2)
        graph.add_edge(1, 2, 1, 0)
        graph.add_edge(1, 3, 1, 3)
        graph.add_edge(2, 3, 2, 1)

        cout, flot, _ = min_cost_flow_dijkstra(graph, 0, 3, 2)
        self.assertEqual(flot, 2)
        self.assertEqual(cout, 5)

if __name__ == "__main__":
    unittest.main()
