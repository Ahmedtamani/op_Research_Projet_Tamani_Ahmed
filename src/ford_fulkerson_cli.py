from __future__ import annotations

import sys
from typing import List, Tuple

from .ford_fulkerson import ford_fulkerson
from .graph import ResidualGraph


def build_demo_graph() -> ResidualGraph:
    graph = ResidualGraph(6)
    graph.add_edge(0, 1, 16)
    graph.add_edge(0, 2, 13)
    graph.add_edge(1, 2, 10)
    graph.add_edge(2, 1, 4)
    graph.add_edge(1, 3, 12)
    graph.add_edge(3, 2, 9)
    graph.add_edge(2, 4, 14)
    graph.add_edge(4, 3, 7)
    graph.add_edge(3, 5, 20)
    graph.add_edge(4, 5, 4)
    return graph


def parse_graph_from_tokens(tokens: List[str]) -> Tuple[ResidualGraph, int, int]:
    if len(tokens) < 4:
        raise ValueError("not enough input tokens")
    it = iter(tokens)
    n = int(next(it))
    m = int(next(it))
    graph = ResidualGraph(n)
    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        cap = float(next(it))
        graph.add_edge(u, v, cap)
    s = int(next(it))
    t = int(next(it))
    return graph, s, t


def main() -> None:
    # Format d'entrée (console) :
    # n m
    # u v cap
    # ... (m lignes)
    # s t
    #
    # Exemple (peut être sauvegardé dans input.txt puis redirigé) :
    # 4 5
    # 0 1 3
    # 0 2 2
    # 1 2 5
    # 1 3 2
    # 2 3 3
    # 0 3
    #
    # Utilisation avec fichier :
    # python -m src.demo_ford_fulkerson < input.txt
    raw = sys.stdin.read().strip()
    if raw:
        tokens = raw.split()
        graph, s, t = parse_graph_from_tokens(tokens)
        source_donnees = "entrée standard (console ou fichier redirigé)"
    else:
        graph = build_demo_graph()
        s, t = 0, 5
        source_donnees = "graphe de démonstration"

    max_flow, flow_per_edge, (cut_s, cut_t) = ford_fulkerson(graph, s, t)

    print("Source des données:", source_donnees)
    print("Max flow:", max_flow)
    print("Flow per edge:")
    for (u, v), flow in sorted(flow_per_edge.items()):
        print(f"  {u} -> {v}: {flow}")
    print("Min cut:")
    print("  S:", cut_s)
    print("  T:", cut_t)


if __name__ == "__main__":
    main()
