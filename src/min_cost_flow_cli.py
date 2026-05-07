from __future__ import annotations

import sys
from typing import List, Tuple

from .graph import ResidualGraph
from .min_cost_flow import min_cost_flow_bellman_ford, min_cost_flow_dijkstra


def parse_graph_from_tokens(tokens: List[str]) -> Tuple[ResidualGraph, int, int, float, str]:
    if len(tokens) < 6:
        raise ValueError("pas assez de données en entrée")
    it = iter(tokens)
    methode = next(it)
    n = int(next(it))
    m = int(next(it))
    graph = ResidualGraph(n)
    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        cap = float(next(it))
        cost = float(next(it))
        graph.add_edge(u, v, cap, cost)
    s = int(next(it))
    t = int(next(it))
    demande = float(next(it))
    return graph, s, t, demande, methode


def main() -> None:
    raw = sys.stdin.read().strip()
    if not raw:
        print("Aucune entrée fournie.")
        return

    graph, s, t, demande, methode = parse_graph_from_tokens(raw.split())

    if methode == "bf":
        cout, flot, flots = min_cost_flow_bellman_ford(graph, s, t, demande)
    elif methode == "dij":
        cout, flot, flots = min_cost_flow_dijkstra(graph, s, t, demande)
    else:
        raise ValueError("methode inconnue (bf ou dij)")

    print("Résultat:")
    print("- Coût total:", cout)
    print("- Flot envoyé:", flot)
    print("- Flot par arc:")
    for (u, v), f in sorted(flots.items()):
        print(f"  {u} -> {v}: {f}")


if __name__ == "__main__":
    main()
