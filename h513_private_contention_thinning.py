"""H513 exact slotted-ALOHA-inspired private multiplicity contention theorem.

For ONE currently needed rank on ORIGINAL freshly dealt 30-card STANDARD,
every seat holding at least one copy independently attempts it with a
probability determined ONLY by its OWN multiplicity. All other seats
reveal a non-target card. This optimizes probability of EXACTLY ONE target
among the simultaneous reveals, not complete-game victory.
"""
from collections import Counter
from itertools import combinations
from math import sqrt


def classes(players):
    if players not in (4, 5, 6):
        raise ValueError("original standard 4/5/6 only")
    result=Counter()
    for triple in combinations(range(30),3):
        holdings=Counter(i%players for i in triple)
        result[tuple(sorted(holdings.values()))]+=1
    assert sum(result.values())==4060
    assert set(result)=={(1,1,1),(1,2),(3,)}
    return {"three_distinct":result[(1,1,1)],
            "two_distinct":result[(1,2)],
            "one_owner":result[(3,)]}


def success(players,q1,q2,q3=1):
    """Exact probability over all C(30,3) physical position triples."""
    if any(not 0<=q<=1 for q in (q1,q2,q3)):
        raise ValueError("invalid independent private transmit probability")
    c=classes(players)
    A,B,C=(c[k] for k in ("three_distinct","two_distinct","one_owner"))
    return (A*3*q1*(1-q1)**2
            +B*(q1*(1-q2)+(1-q1)*q2)+C*q3)/4060


def closed_form_best(players):
    """Global optimum for independent equal-by-multiplicity contention.

    q3=1. For q1<=1/2, q2=1; for q1>=1/2, q2=0.
    Exact derivative roots reduce global maximization to a finite list.
    """
    c=classes(players)
    A,B=c["three_distinct"],c["two_distinct"]
    assert B < 3*A
    root=(4-sqrt(16-12*(1-B/(3*A))))/6
    assert 0<root<1/3
    candidates=[(0,1), (root,1), (.5,1),
                (.5,0), (1,0)]
    if B<=A:
        z=sqrt(1-B/A)
        for q in ((2-z)/3,(2+z)/3):
            if .5<=q<=1:
                candidates.append((q,0))
    ranked=sorted(((success(players,q1,q2),q1,q2)
                  for q1,q2 in candidates), reverse=True)
    top=ranked[0]
    assert abs(top[1]-root)<1e-12 and top[2]==1, (players, ranked)
    return {"players":players,"position_triples":4060,
            "allocation_classes":c,
            "optimal_q_one_copy":root,
            "optimal_q_two_copies":1.,
            "optimal_q_three_copies":1.,
            "optimal_singleton_probability":top[0],
            "uniform_one_third":success(players,1/3,1/3,1/3),
            "multiplicity_naive":success(players,1/3,1/2,1),
            "always_play":success(players,1,1,1),
            "candidate_extrema":len(candidates)}


def independent_distribution(players,q1,q2,q3=1):
    """Different seat-by-seat Bernoulli enumeration, not cubic formula."""
    out=0.
    for trip in combinations(range(30),3):
        ownership=Counter(i%players for i in trip)
        attempts=[(q1 if multiplicity==1 else q2 if multiplicity==2 else q3)
                  for multiplicity in ownership.values()]
        exact_one=sum(p*__import__("math").prod(1-other for j,other in enumerate(attempts)
                                               if j!=i)
                      for i,p in enumerate(attempts))
        out+=exact_one
    return out/4060


if __name__=="__main__":
    for n in (4,5,6):
        print("H513_EXACT_CONTENTION",closed_form_best(n),flush=True)
