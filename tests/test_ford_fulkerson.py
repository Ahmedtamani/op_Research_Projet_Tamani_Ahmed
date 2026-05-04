from __future__ import annotations

import unittest

from src.ford_fulkerson import ford_fulkerson
from src.graph import ResidualGraph


class FordFulkersonTests(unittest.TestCase):
    def test_ford_fulkerson_basic(self) -> None:
        graph = ResidualGraph(4)
        graph.add_edge(0, 1, 3)
        graph.add_edge(0, 2, 2)
        graph.add_edge(1, 2, 5)
        graph.add_edge(1, 3, 2)
        graph.add_edge(2, 3, 3)

        max_flow, flow_per_edge, (cut_s, cut_t) = ford_fulkerson(graph, 0, 3)

        self.assertEqual(max_flow, 5)
        self.assertEqual(flow_per_edge[(0, 1)] + flow_per_edge[(0, 2)], max_flow)
        self.assertIn(0, cut_s)
        self.assertIn(3, cut_t)


if __name__ == "__main__":
    unittest.main()
