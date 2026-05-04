from __future__ import annotations

from typing import List

from .graph import ResidualGraph


def detect_negative_cycle(graph: ResidualGraph) -> bool:
    """Détecte un cycle négatif dans le graphe résiduel (capacité > 0)."""
    n = graph.n
    dist: List[float] = [0.0] * n

    for _ in range(n - 1):
        updated = False
        for u in range(n):
            for edge in graph.adj[u]:
                if edge.cap > 0 and dist[u] + edge.cost < dist[edge.to]:
                    dist[edge.to] = dist[u] + edge.cost
                    updated = True
        if not updated:
            break

    for u in range(n):
        for edge in graph.adj[u]:
            if edge.cap > 0 and dist[u] + edge.cost < dist[edge.to]:
                return True

    return False


def assert_no_negative_cycle(graph: ResidualGraph) -> None:
    if detect_negative_cycle(graph):
        raise ValueError("cycle négatif détecté dans le graphe résiduel")
