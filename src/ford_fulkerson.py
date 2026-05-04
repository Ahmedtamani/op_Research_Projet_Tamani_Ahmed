from __future__ import annotations

from collections import deque
from typing import Dict, List, Optional, Tuple

from .graph import ResidualGraph


def _bfs_path(graph: ResidualGraph, s: int, t: int) -> Optional[List[Tuple[int, int]]]:
    parent: List[Optional[Tuple[int, int]]] = [None] * graph.n
    queue = deque([s])
    parent[s] = (-1, -1)

    while queue:
        u = queue.popleft()
        for i, edge in enumerate(graph.adj[u]):
            if edge.cap > 0 and parent[edge.to] is None:
                parent[edge.to] = (u, i)
                if edge.to == t:
                    queue.clear()
                    break
                queue.append(edge.to)

    if parent[t] is None:
        return None

    path: List[Tuple[int, int]] = []
    v = t
    while v != s:
        u, idx = parent[v]
        path.append((u, idx))
        v = u
    path.reverse()
    return path


def ford_fulkerson(graph: ResidualGraph, s: int, t: int) -> Tuple[float, Dict[Tuple[int, int], float], Tuple[List[int], List[int]]]:
    if s == t:
        raise ValueError("source and sink must be different")

    max_flow = 0.0
    while True:
        path = _bfs_path(graph, s, t)
        if path is None:
            break

        bottleneck = min(graph.adj[u][idx].cap for u, idx in path)
        for u, idx in path:
            edge = graph.adj[u][idx]
            edge.cap -= bottleneck
            graph.adj[edge.to][edge.rev].cap += bottleneck

        max_flow += bottleneck

    flow_per_edge: Dict[Tuple[int, int], float] = {}
    for u, idx in graph.original_edges:
        edge = graph.adj[u][idx]
        flow_per_edge[(u, edge.to)] = graph.edge_flow(u, idx)

    reachable = _reachable_from_source(graph, s)
    cut_s = [v for v in range(graph.n) if reachable[v]]
    cut_t = [v for v in range(graph.n) if not reachable[v]]
    return max_flow, flow_per_edge, (cut_s, cut_t)


def _reachable_from_source(graph: ResidualGraph, s: int) -> List[bool]:
    seen = [False] * graph.n
    queue = deque([s])
    seen[s] = True
    while queue:
        u = queue.popleft()
        for edge in graph.adj[u]:
            if edge.cap > 0 and not seen[edge.to]:
                seen[edge.to] = True
                queue.append(edge.to)
    return seen
