from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class Edge:
    to: int
    rev: int
    cap: float
    cost: float = 0.0
    original_cap: float = 0.0


class ResidualGraph:
    def __init__(self, n: int) -> None:
        self.n = n
        self.adj: List[List[Edge]] = [[] for _ in range(n)]
        self._original_edges: List[Tuple[int, int]] = []

    def add_edge(self, u: int, v: int, cap: float, cost: float = 0.0) -> None:
        if cap < 0:
            raise ValueError("capacity must be non-negative")
        fwd = Edge(to=v, rev=len(self.adj[v]), cap=cap, cost=cost, original_cap=cap)
        rev = Edge(to=u, rev=len(self.adj[u]), cap=0.0, cost=-cost, original_cap=0.0)
        self.adj[u].append(fwd)
        self.adj[v].append(rev)
        self._original_edges.append((u, len(self.adj[u]) - 1))

    @property
    def original_edges(self) -> List[Tuple[int, int]]:
        return list(self._original_edges)

    def edge_flow(self, u: int, idx: int) -> float:
        edge = self.adj[u][idx]
        return edge.original_cap - edge.cap
