from __future__ import annotations

from dataclasses import dataclass
import heapq
from typing import Dict, List, Optional, Tuple

from .graph import ResidualGraph
from .negative_cycle import assert_no_negative_cycle


@dataclass
class Chemin:
    dist: List[float]
    parent: List[Optional[Tuple[int, int]]]


def _reconstruire_chemin(parent: List[Optional[Tuple[int, int]]], s: int, t: int) -> List[Tuple[int, int]]:
    if parent[t] is None:
        return []
    chemin: List[Tuple[int, int]] = []
    v = t
    while v != s:
        u, idx = parent[v]
        chemin.append((u, idx))
        v = u
    chemin.reverse()
    return chemin


def _bellman_ford(graph: ResidualGraph, s: int) -> Chemin:
    n = graph.n
    dist = [float("inf")] * n
    parent: List[Optional[Tuple[int, int]]] = [None] * n
    dist[s] = 0.0

    for _ in range(n - 1):
        updated = False
        for u in range(n):
            if dist[u] == float("inf"):
                continue
            for i, edge in enumerate(graph.adj[u]):
                if edge.cap > 0 and dist[u] + edge.cost < dist[edge.to]:
                    dist[edge.to] = dist[u] + edge.cost
                    parent[edge.to] = (u, i)
                    updated = True
        if not updated:
            break

    for u in range(n):
        if dist[u] == float("inf"):
            continue
        for edge in graph.adj[u]:
            if edge.cap > 0 and dist[u] + edge.cost < dist[edge.to]:
                raise ValueError("cycle négatif détecté pendant Bellman-Ford")

    return Chemin(dist=dist, parent=parent)


def _extraire_flots(graph: ResidualGraph) -> Dict[Tuple[int, int], float]:
    flots: Dict[Tuple[int, int], float] = {}
    for u, idx in graph.original_edges:
        edge = graph.adj[u][idx]
        flots[(u, edge.to)] = graph.edge_flow(u, idx)
    return flots


def _dijkstra_renormalise(graph: ResidualGraph, s: int, potentiels: List[float]) -> Chemin:
    n = graph.n
    dist = [float("inf")] * n
    parent: List[Optional[Tuple[int, int]]] = [None] * n
    dist[s] = 0.0
    heap = [(0.0, s)]

    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for i, edge in enumerate(graph.adj[u]):
            if edge.cap <= 0:
                continue
            cout_reduit = edge.cost + potentiels[u] - potentiels[edge.to]
            if cout_reduit < 0:
                raise ValueError("coût réduit négatif: vérifier les potentiels")
            nd = d + cout_reduit
            if nd < dist[edge.to]:
                dist[edge.to] = nd
                parent[edge.to] = (u, i)
                heapq.heappush(heap, (nd, edge.to))

    for v in range(n):
        if dist[v] < float("inf"):
            potentiels[v] += dist[v]

    return Chemin(dist=dist, parent=parent)


def min_cost_flow_bellman_ford(
    graph: ResidualGraph, s: int, t: int, demande: float
) -> Tuple[float, float, Dict[Tuple[int, int], float]]:
    if s == t:
        raise ValueError("source et puits doivent être différents")
    if demande < 0:
        raise ValueError("demande doit être positive")

    assert_no_negative_cycle(graph)

    cout_total = 0.0
    flot_envoye = 0.0

    while flot_envoye < demande:
        chemin = _bellman_ford(graph, s)
        path = _reconstruire_chemin(chemin.parent, s, t)
        if not path:
            break

        goulot = min(graph.adj[u][idx].cap for u, idx in path)
        goulot = min(goulot, demande - flot_envoye)

        for u, idx in path:
            edge = graph.adj[u][idx]
            edge.cap -= goulot
            graph.adj[edge.to][edge.rev].cap += goulot
            cout_total += goulot * edge.cost

        flot_envoye += goulot

    flots = _extraire_flots(graph)
    return cout_total, flot_envoye, flots


def min_cost_flow_dijkstra(
    graph: ResidualGraph, s: int, t: int, demande: float
) -> Tuple[float, float, Dict[Tuple[int, int], float]]:
    if s == t:
        raise ValueError("source et puits doivent être différents")
    if demande < 0:
        raise ValueError("demande doit être positive")

    assert_no_negative_cycle(graph)

    potentiels = [0.0] * graph.n
    init = _bellman_ford(graph, s)
    for v, d in enumerate(init.dist):
        if d < float("inf"):
            potentiels[v] = d
    cout_total = 0.0
    flot_envoye = 0.0

    while flot_envoye < demande:
        chemin = _dijkstra_renormalise(graph, s, potentiels)
        path = _reconstruire_chemin(chemin.parent, s, t)
        if not path:
            break

        goulot = min(graph.adj[u][idx].cap for u, idx in path)
        goulot = min(goulot, demande - flot_envoye)

        for u, idx in path:
            edge = graph.adj[u][idx]
            edge.cap -= goulot
            graph.adj[edge.to][edge.rev].cap += goulot
            cout_total += goulot * edge.cost

        flot_envoye += goulot

    flots = _extraire_flots(graph)
    return cout_total, flot_envoye, flots


