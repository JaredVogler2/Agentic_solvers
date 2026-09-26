"""GR-001 baseline: exact deck uniqueness for NetworkX graph atlas orders 3..7.

Canonicalization is deliberately brute-force over all vertex permutations so this
baseline does not depend on graph hashing or a canonical-labeling package.
"""
import itertools
import collections
import networkx as nx

def canonical_bits(g):
    g = nx.convert_node_labels_to_integers(g)
    n = g.number_of_nodes()
    best = None
    for p in itertools.permutations(range(n)):
        bits = "".join(
            "1" if g.has_edge(p[i], p[j]) else "0"
            for i in range(n) for j in range(i + 1, n)
        )
        if best is None or bits < best:
            best = bits
    return best

def deck_signature(g):
    cards = []
    nodes = list(g.nodes())
    for v in nodes:
        h = g.subgraph([u for u in nodes if u != v]).copy()
        cards.append(canonical_bits(h))
    return tuple(sorted(cards))

graphs = [g for g in nx.graph_atlas_g() if 3 <= g.number_of_nodes() <= 7]
buckets = collections.defaultdict(list)
for g in graphs:
    buckets[(g.number_of_nodes(), deck_signature(g))].append(g)

collisions = [xs for xs in buckets.values() if len(xs) > 1]
counts = collections.Counter(g.number_of_nodes() for g in graphs)
print("counts_by_order", dict(sorted(counts.items())))
print("total", len(graphs))
print("deck_collisions", len(collisions))
assert len(graphs) == 1249
assert not collisions
