import unittest

from src.graph import ResidualGraph
from src.negative_cycle import detect_negative_cycle


class NegativeCycleTests(unittest.TestCase):
    def test_detect_negative_cycle(self) -> None:
        graph = ResidualGraph(3)
        graph.add_edge(0, 1, 1, -2)
        graph.add_edge(1, 2, 1, -2)
        graph.add_edge(2, 0, 1, -2)

        self.assertTrue(detect_negative_cycle(graph))


if __name__ == "__main__":
    unittest.main()
