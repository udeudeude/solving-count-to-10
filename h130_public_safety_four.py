"""H130: Publicly verifiable pointwise safety shield for a team plan.

FOUR STANDARD after six rounds: enumerate every original-rank-compatible
2,2,1,1 allocation under the *frozen* H110 opening, and veto the entire
candidate publicly unless every hypothetical H110-winning physical world
also wins with the H128 proposed team prescriptions.

All real players compute the same PUBLIC verdict. Only own cards are
used to select a prescribed action. No actual hidden-hand access.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random

from h128_four_true_prior import (
    compatible, subtract, winner, frozen_h110_four, plan,
)
from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


@lru_cache(maxsize=512)
def certified_public_plan(prefix):
    """(safe seat maps or None, (worlds, old_win_worlds, losses, gains)).

    The certificate uses support, not calibrated probabilities.
    As long as the public-history compatibility model includes every
    actual physical deal, zero harmed winning worlds is a mathematical
    no-regression guarantee, not a sample-statistics conjecture.
    """
    prefix = tuple(prefix)
    candidate, _ = plan(prefix, 2, "initial")
    shown = Counter(value for _before, moves, _after in prefix
                    for _seat, value in moves)
    pool = tuple(3 - shown[v] for v in range(1, 11))
    reference = frozen_h110_four()
    pair_options = tuple(h for h in combinations_with_replacement(range(1,11), 2)
                         if subtract(pool, h) is not None)
    one_options = tuple((v,) for v in range(1,11) if pool[v-1] > 0)
    allowed = tuple(tuple(h for h in (pair_options if seat < 2 else one_options)
                          if compatible(prefix, seat, h, reference))
                    for seat in range(4))
    target = prefix[-1][2]
    seen = 0
    old_wins = 0
    losses = gains = 0
    for h0 in allowed[0]:
        left0 = subtract(pool, h0)
        for h1 in allowed[1]:
            left1 = subtract(left0, h1)
            if left1 is None:
                continue
            old0 = reference(h0, target, prefix, 0, Random(0))
            old1 = reference(h1, target, prefix, 1, Random(0))
            for h2 in allowed[2]:
                left2 = subtract(left1, h2)
                if left2 is None:
                    continue
                for h3 in allowed[3]:
                    left3 = subtract(left2, h3)
                    if left3 is None or any(left3):
                        continue
                    # Only jointly feasible worlds belong to H128's tables.
                    # A locally compatible pair may have no completion.
                    assert h0 in candidate[0] and h1 in candidate[1]
                    new0 = candidate[0][h0]
                    new1 = candidate[1][h1]
                    seen += 1
                    before = winner(target, h0, h1, h2, h3, old0, old1)
                    after = winner(target, h0, h1, h2, h3, new0, new1)
                    old_wins += before
                    losses += int(before and not after)
                    gains += int(after and not before)
    assert seen and old_wins >= losses
    # The rule depends only on PUBLIC support of the frozen opening,
    # never the real deal. If unsafe, both seats retain H110.
    return (candidate if not losses else None, (seen, old_wins, losses, gains))


@dataclass(frozen=True)
class CertifiedFourTeam:
    def __call__(self, hand, target, history, player, rng):
        old = frozen_h110_four()(hand, target, history, player, rng)
        if len(history) != 6 or player not in (0,1) or len(hand) != 2:
            return old
        mapping, _ = certified_public_plan(tuple(history))
        if mapping is None:
            return old
        return mapping[player].get(tuple(sorted(hand)), old)


def cohort(start, n, audit=24):
    arms = {"h110": frozen_h110_four(),
            "h128": __import__("h128_four_true_prior").CorrectedFourTeam(2),
            "h130_certified": CertifiedFourTeam()}
    outcomes = {key: bytearray(n) for key in arms}
    first = {}
    certified = Counter()
    for i in range(n):
        seed = start+i
        hands = deal(4, Random(seed))
        traces = {}
        for name, policy in arms.items():
            won, trace = play(hands, policy, Random(seed+10_000_000),
                              cards_per_turn=1, trace=True)
            outcomes[name][i] = won
            traces[name] = trace
            if i<audit or name!="h110" and trace != traces["h110"]:
                assert (independent_replay(hands, trace)>10)==won
                for r,(_before,moves,_after) in enumerate(trace):
                    assert tuple(p for p,v in moves)==((0,1,2,3) if r<7 else (0,1))
        old = traces["h110"]
        assert traces["h128"][:6] == old[:6] == traces["h130_certified"][:6]
        if len(old)>6:
            mapping, (worlds, old_wins, losses, gains) = certified_public_plan(old[:6])
            certified["reached"] += 1
            certified["approved" if mapping is not None else "vetoed"] += 1
            certified["counterfactual_gains"] += gains
            certified["counterfactual_losses"] += losses
            if i<audit or traces["h130_certified"] != old:
                left=[list(h) for h in hands]
                for _t,moves,_a in old[:6]:
                    for p,v in moves:left[p].remove(v)
                for seat in range(4):
                    assert compatible(old[:6],seat,tuple(sorted(left[seat])),arms["h110"])
                if mapping is None:
                    assert traces["h130_certified"] == old, (seed,"veto did not restore old")
        for name in ("h128","h130_certified"):
            if outcomes[name][i] and not outcomes["h110"][i]:
                first.setdefault((name,"rescue"),seed)
            if outcomes["h110"][i] and not outcomes[name][i]:
                first.setdefault((name,"regression"),seed)
            if traces[name]!=old:
                first.setdefault((name,"change"),seed)
        assert not (outcomes["h110"][i] and not outcomes["h130_certified"][i]), (
            "violated exact pointwise dominance", seed)
    print("H130_CERTIFIED",start,n,
          "wins",{name:sum(out) for name,out in outcomes.items()},
          "certificates",dict(certified),
          "first_witnesses",{str(k):v for k,v in first.items()},flush=True)
    for name in ("h128","h130_certified"):
        print("H130_PAIRED",start,n,name,paired(outcomes[name],outcomes["h110"]),flush=True)
    return outcomes


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=24)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
