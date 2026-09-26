"""Independent predicate for graceful-label certificates."""
def validate(edges, labels):
    vertices={x for e in edges for x in e}
    if set(labels)!=vertices:
        return False
    n=len(vertices)
    if sorted(labels.values()) != list(range(n)):
        return False
    if len(edges)!=n-1:
        return False
    diffs=[abs(labels[a]-labels[b]) for a,b in edges]
    return sorted(diffs)==list(range(1,n))
