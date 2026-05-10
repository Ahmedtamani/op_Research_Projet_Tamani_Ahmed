# Projet Recherche Opérationnelle — Flots en réseaux

Implémentation from scratch (sans NetworkX ni aucune librairie de flots) des algorithmes :

1. **Ford-Fulkerson** (variante Edmonds-Karp / BFS) — flot maximum + coupe minimale
2. **Flot à coût minimum** par chemins augmentants répétés :
   - 2.1 Bellman-Ford (gère les coûts négatifs)
   - 2.2 Dijkstra + renormalisation des potentiels (Johnson)
3. **Détection de cycles négatifs** (Bellman-Ford généralisé, source virtuelle de potentiel 0)

---

## Structure des fichiers

```
src/
    graph.py               # Structure de données : ResidualGraph + Edge
    ford_fulkerson.py      # Algorithme de Ford-Fulkerson (BFS)
    ford_fulkerson_cli.py  # Interface console pour Ford-Fulkerson
    min_cost_flow.py       # Bellman-Ford MCF + Dijkstra MCF
    min_cost_flow_cli.py   # Interface console pour le flot à coût min
    negative_cycle.py      # Détection / assertion de cycles négatifs
tests/
    test_ford_fulkerson.py
    test_min_cost_flow.py
    test_negative_cycle.py
input_ford.txt             # Exemple de graphe pour Ford-Fulkerson
input_mincost.txt          # Exemple de graphe pour le flot à coût min
```

---

## Prérequis

Python 3.10+, aucune dépendance externe.

---

## Lancer les tests

```bash
python -m pytest tests/
# ou
python -m unittest discover -s tests
```

---

## Ford-Fulkerson (flot max / coupe min)

### Format d'entrée

```
<n> <m>
<u1> <v1> <cap1>
...
<s> <t>
```

### Via fichier redirigé

```bash
python -m src.ford_fulkerson_cli < input_ford.txt
```

### Sortie

```
Résultat:
- Source des données: entrée standard (console ou fichier redirigé)
- Valeur du flot max: 5.0
- Flot par arc:
  0 -> 1: 3.0
  0 -> 2: 2.0
  ...
- Coupe minimale:
  S: [0, ...]
  T: [..., 3]
```

> Si aucune entrée n'est fournie, un graphe de démonstration à 6 nœuds est utilisé automatiquement.

---

## Flot à coût minimum

### Format d'entrée

```
<methode: bf|dij> <n> <m>
<u1> <v1> <cap1> <cost1>
...
<s> <t> <demande>
```

### Via fichier redirigé

```bash
python -m src.min_cost_flow_cli < input_mincost.txt
```

### Sortie

```
Résultat:
- Coût total: 5.0
- Flot envoyé: 2.0
- Flot par arc:
  0 -> 1: 2.0
  ...
```

### Méthodes disponibles

| Clé   | Algorithme                              | Remarques                              |
|-------|-----------------------------------------|----------------------------------------|
| `bf`  | Bellman-Ford                            | Supporte les coûts négatifs            |
| `dij` | Dijkstra + renormalisation (Johnson)    | Plus efficace, nécessite coûts ≥ 0 après potentiels |

---

## Détection de cycles négatifs

`detect_negative_cycle(graph)` retourne `True` si le graphe résiduel contient un cycle de coût négatif (avec capacité résiduelle > 0).

Elle est appelée automatiquement au début de chaque algorithme de flot à coût minimum via `assert_no_negative_cycle`, qui lève une `ValueError` en cas de cycle détecté.

```python
from src.graph import ResidualGraph
from src.negative_cycle import detect_negative_cycle

graph = ResidualGraph(3)
graph.add_edge(0, 1, 1, -2)
graph.add_edge(1, 2, 1, -2)
graph.add_edge(2, 0, 1, -2)

print(detect_negative_cycle(graph))  # True
```

---

## Exemples de fichiers d'entrée

### `input_ford.txt`

```
4 5
0 1 3
0 2 2
1 2 5
1 3 2
2 3 3
0 3
```

### `input_mincost.txt`

```
bf 4 5
0 1 2 1
0 2 1 2
1 2 1 0
1 3 1 3
2 3 2 1
0 3 2
```
