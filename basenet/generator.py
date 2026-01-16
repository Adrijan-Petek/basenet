from __future__ import annotations

import json
import random
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Graph:
    """A lightweight undirected graph representation."""

    nodes: list[str]
    edges: list[tuple[str, str]]

    def to_dict(self) -> dict:
        return {"nodes": self.nodes, "edges": [list(e) for e in self.edges]}

    def to_json(self, indent: int = 2) -> str:
        """Serialize the graph to JSON."""
        return json.dumps(self.to_dict(), indent=indent, sort_keys=True)


def _neighbors(edges: list[tuple[str, str]]) -> dict[str, set[str]]:
    adj: dict[str, set[str]] = {}
    for a, b in edges:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    return adj


def is_connected(nodes: list[str], edges: list[tuple[str, str]]) -> bool:
    """Return True if the undirected graph is connected (or empty)."""
    if not nodes:
        return True
    adj = _neighbors(edges)
    seen = set()
    stack = [nodes[0]]
    while stack:
        cur = stack.pop()
        if cur in seen:
            continue
        seen.add(cur)
        stack.extend(n for n in adj.get(cur, set()) if n not in seen)
    return len(seen) == len(nodes)


def generate_graph(
    num_nodes: int,
    edge_probability: float = 0.15,
    *,
    seed: Optional[int] = None,
    ensure_connected: bool = True,
    prefix: str = "n",
) -> Graph:
    """Generate a random undirected graph.

    Args:
        num_nodes: Number of nodes to generate.
        edge_probability: Probability of an edge between any pair of nodes.
        seed: Optional seed for reproducibility.
        ensure_connected: If True, guarantees at least one spanning tree.
        prefix: Node name prefix.

    Returns:
        Graph: Generated graph.
    """
    if num_nodes < 0:
        raise ValueError("num_nodes must be >= 0")
    if not (0.0 <= edge_probability <= 1.0):
        raise ValueError("edge_probability must be between 0 and 1")

    rng = random.Random(seed)
    nodes = [f"{prefix}{i}" for i in range(num_nodes)]
    edges: set[tuple[str, str]] = set()

    # Optional: ensure connectivity by creating a random spanning tree first.
    if ensure_connected and num_nodes > 1:
        for i in range(1, num_nodes):
            a = nodes[i]
            b = nodes[rng.randrange(0, i)]
            edges.add(tuple(sorted((a, b))))

    # Add extra random edges.
    for i in range(num_nodes):
        for j in range(i + 1, num_nodes):
            if rng.random() < edge_probability:
                edges.add((nodes[i], nodes[j]))

    edges_list = sorted(edges)
    if ensure_connected and not is_connected(nodes, edges_list):
        # In the very unlikely event connectivity is broken (e.g., if ensure_connected=False
        # or if nodes is empty), repair with an extra pass.
        edges_list = _repair_connectivity(nodes, edges_list, rng)

    return Graph(nodes=nodes, edges=edges_list)


def _repair_connectivity(nodes: list[str], edges: list[tuple[str, str]], rng: random.Random) -> list[tuple[str, str]]:
    adj = _neighbors(edges)
    # Find components.
    unvisited = set(nodes)
    components: list[list[str]] = []
    while unvisited:
        start = next(iter(unvisited))
        stack = [start]
        comp = []
        while stack:
            cur = stack.pop()
            if cur not in unvisited:
                continue
            unvisited.remove(cur)
            comp.append(cur)
            stack.extend(adj.get(cur, set()))
        components.append(comp)

    if len(components) <= 1:
        return edges

    # Connect components by adding edges between them.
    new_edges = set(map(tuple, edges))
    for i in range(1, len(components)):
        a = rng.choice(components[i - 1])
        b = rng.choice(components[i])
        new_edges.add(tuple(sorted((a, b))))

    return sorted(new_edges)
