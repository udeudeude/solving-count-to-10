"""H243: exact zero-error one-turn obsolete-card bit codebook theorem.

For each possible private hand with a particular public history, input the
set of *numerically obsolete*, thus immediately count-neutral, actions.
A public bit decoder is a GLOBAL coloring of rank symbols into 0/1. For every
private support where either bit may need communicating, both colors must
be represented. Otherwise that hand cannot send at least one bit safely.
This exact finite solver is analytical only, not a live policy.
"""
from itertools import product


def all_codebooks(supports):
    sets=tuple(frozenset(h) for h in supports)
    if not sets or any(not s for s in sets):
        raise ValueError("nonempty family of nonempty rank supports required")
    alphabet=tuple(sorted(set.union(*(set(h) for h in sets))))
    if any(not isinstance(v,int) or v<1 or v>10 for v in alphabet):
        raise ValueError("ranks must be physical 1..10")
    for bits in product((0,1),repeat=len(alphabet)):
        assigned=dict(zip(alphabet,bits))
        covered=tuple(len({assigned[v] for v in hand})==2
                      for hand in sets)
        yield assigned,covered


def best_codebook(supports):
    """Exact maximum private-support coverage, no original-deal distribution."""
    pairs=tuple(all_codebooks(supports))
    if not pairs:
        raise ValueError("empty codebook enumeration")
    best=max(pairs,key=lambda item:sum(item[1]))
    return dict(labels=best[0],supported=sum(best[1]),
                total=len(best[1]),fraction=sum(best[1])/len(best[1]),
                all_supported=all(best[1]),
                number_codebooks=len(pairs))


def certify_triangle_obstruction():
    triangle=((2,4),(4,6),(2,6))
    result=best_codebook(triangle)
    assert result["supported"]==2 and result["total"]==3
    assert not result["all_supported"] and result["number_codebooks"]==8
    # H242's engineered two-symbol alphabets are each trivially decodable,
    # but a heterogeneous family of such private alternatives need not be.
    for pair in ((5,7),(2,7),(3,4)):
        assert best_codebook((pair,))["all_supported"]
    return result


if __name__=="__main__":
    print("H243_TRIANGLE_ZERO_ERROR_OBSTRUCTION",certify_triangle_obstruction())
