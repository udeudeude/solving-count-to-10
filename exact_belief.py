"""Exact conditional belief sampling for the six-player final two rounds.

A SIX-PLAYER RESEARCH EXPERIMENT, not an omniscient playable policy.

At round four, each player privately knows only their own two remaining
cards and the previous public attributable moves. The previous three
rounds of the champion are deterministic and publicly specified. Enumerate
which hypothetical two-card hands each opponent COULD have while still
having made the observed choices. Dynamic programming over the remaining
ten physical cards gives exact posterior weights for all compatible
allocations. Sample that posterior, forecast the final two rounds, and
decide whether to depart from the champion.

The *simulated* hands are constructed from the player's observation. The
REAL hands of other players are never passed to this decision function.

The distribution is exact only for this deterministic known earlier
strategy and the specified physical-card dealing model. For the single
designated deviator, the model of others' fourth-round actions is exact,
since all other players follow the champion. For an all-players variant,
the opponent-action model is an approximation.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb, log2
from random import Random

from bayesian_endgame import champion, advance, public_pool, cohort, paired, report


def candidate_pairs(pool):
    counts = Counter(pool)
    vals = sorted(counts)
    return tuple((v, w) for i, v in enumerate(vals) for w in vals[i:]
                 if counts[v] >= (2 if v == w else 1)
                 and counts[w] >= 1)


def prior_play_compatible(base, hand, history, player):
    """Check that a hypothetical *current* two-card hand explains all acts."""
    prior = []
    for before, moves, after in history:
        played = [v for p, v in moves if p == player]
        if len(played) != 1:
            raise ValueError("requires six active one-card players in each prior round")
        prior.append(played[0])
    for r, (before, moves, after) in enumerate(history):
        prehand = tuple(hand) + tuple(prior[r:])
        prediction = base(prehand, before, history[:r], player, Random(0))
        if prediction != prior[r]:
            return False
    return True


class ExactPublicPosterior:
    """Uniform over physical-card allocations consistent with past actions.

    Each physical card copy is distinguishable for counting probability.
    Each unordered two-card hand is a choice of two from remaining copies.
    The total number of unconstrained allocations is
    C(10,2)*C(8,2)*C(6,2)*C(4,2)*C(2,2) = 113400.
    """
    def __init__(self, base, own_hand, history, me):
        if len(history) != 3 or len(own_hand) != 2:
            raise ValueError("only six-player penultimate-round states supported")
        self.me = me
        self.others = tuple(p for p in range(6) if p != me)
        self.pool = public_pool(own_hand, history)
        self.counts = tuple(Counter(self.pool).get(v, 0) for v in range(1,11))
        possibilities = candidate_pairs(self.pool)
        self.options = tuple(tuple((v,w) for v,w in possibilities
                                   if prior_play_compatible(base, (v,w), history, p))
                             for p in self.others)
        if any(not x for x in self.options):
            raise AssertionError("public transcript impossible under base policy")

        @lru_cache(maxsize=None)
        def count(i, remaining):
            if i == 5:
                return int(all(x == 0 for x in remaining))
            total = 0
            for v,w in self.options[i]:
                x,y=v-1,w-1
                if remaining[x] < (2 if x == y else 1) or remaining[y] < 1:
                    continue
                ways = comb(remaining[x], 2) if x == y else remaining[x]*remaining[y]
                nxt = list(remaining)
                nxt[x] -= 1
                nxt[y] -= 1
                total += ways * count(i+1, tuple(nxt))
            return total
        self._count = count
        self.total = count(0, self.counts)
        if self.total <= 0 or self.total > 113400:
            raise AssertionError("invalid exact posterior support")

    @property
    def information_bits(self):
        return log2(113400 / self.total)

    def draw(self, rng):
        """Sample exactly under the posterior, respecting physical-card weights."""
        leftover = self.counts
        selected = {}
        for i,p in enumerate(self.others):
            alternatives = []
            total = 0
            for v,w in self.options[i]:
                x,y=v-1,w-1
                if leftover[x] < (2 if x == y else 1) or leftover[y] < 1:
                    continue
                weight = (comb(leftover[x], 2) if x == y else
                          leftover[x] * leftover[y])
                nxt = list(leftover)
                nxt[x] -= 1
                nxt[y] -= 1
                nxt = tuple(nxt)
                weight *= self._count(i+1, nxt)
                if weight:
                    total += weight
                    alternatives.append((total, (v,w), nxt))
            if total != self._count(i, leftover):
                raise AssertionError("posterior dynamic-programming count mismatch")
            number = rng.randrange(total)
            cutoff, chosen, next_counts = next(
                item for item in alternatives if number < item[0])
            selected[p] = chosen
            leftover = next_counts
        if any(leftover):
            raise AssertionError("posterior sample leaves unmatched cards")
        return selected


@dataclass(frozen=True)
class ExactBeliefDecision:
    base: object
    seat_mode: str = "zero"       # zero, target, all
    samples: int = 16
    objective: str = "win"        # win, hybrid
    margin: float = 0.0

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        if self.seat_mode == "zero" and player != 0:
            return old
        if self.seat_mode == "target" and player != (target-1)%6:
            return old
        a,b=hand
        posterior = ExactPublicPosterior(self.base, hand, history, player)
        seed = 4201 + a*731 + b*1543 + player*7919 + target*131
        for _, moves, after in history:
            seed = (seed * 1664525 + 1013904223
                    + after + sum(p*31+v for p,v in moves)) % (2**32)
        guess = Random(seed)
        scores = {a:0.0,b:0.0}
        for _ in range(self.samples):
            other = posterior.draw(guess)
            possible = {player: (a,b), **other}
            their_moves = {p:self.base(tuple(possible[p]),target,
                                      history,p,guess)
                           for p in range(6) if p != player}
            for action in (a,b):
                moves = [action if p==player else their_moves[p]
                         for p in range(6)]
                current = advance(target,moves)
                if current == 11:
                    end = 11
                else:
                    leftovers = []
                    for p in range(6):
                        cards = possible[p]
                        leftovers.append(cards[0] if cards[1] == moves[p]
                                         else cards[1])
                    end = advance(current,leftovers)
                value = float(end == 11)
                if self.objective == "hybrid":
                    value = 12*value + (end-target)
                scores[action] += value
        chosen = a if scores[a]>scores[b] else b
        if scores[chosen]-scores[old] <= self.margin*self.samples:
            return old
        return chosen


def audit_information(start=78000000, n=80):
    """Auditor checks posterior against real hidden hands without policy access."""
    from game import deal, play
    totals=[]
    support=[]
    for seed in range(start,start+n):
        hands=deal(6,Random(seed))
        _, trace=play(hands,champion(),Random(seed+10000000),trace=True)
        if len(trace)<4:
            continue
        left=[list(h) for h in hands]
        for _,choices,_ in trace[:3]:
            for p,v in choices:
                left[p].remove(v)
        for player in range(6):
            post=ExactPublicPosterior(champion(),left[player],trace[:3],player)
            real={p:tuple(sorted(left[p])) for p in post.others}
            self_check=all(real[p] in post.options[i]
                           for i,p in enumerate(post.others))
            assert self_check, (seed, player, real, post.options)
            totals.append(post.information_bits)
            support.append(post.total)
            for k in range(2):
                imagined=post.draw(Random(seed*7919 + 17*player + k))
                assert Counter(x for p in imagined for x in imagined[p]) == Counter(post.pool)
                for i,p in enumerate(post.others):
                    assert tuple(sorted(imagined[p])) in post.options[i]
    print("EXACT_POSTERIOR_AUDIT", "states",len(totals),
          "mean_information_bits",round(sum(totals)/len(totals),4),
          "mean_support",round(sum(support)/len(support),1),
          "min_support",min(support),"max_support",max(support),flush=True)


def run():
    base=champion()
    policies={
        "seat0_exact_win": ExactBeliefDecision(base,"zero",16,"win"),
        "seat_target_exact_win": ExactBeliefDecision(base,"target",16,"win"),
        "seat0_exact_hybrid": ExactBeliefDecision(base,"zero",16,"hybrid"),
        "all_exact_win": ExactBeliefDecision(base,"all",12,"win"),
    }
    audit_information(n=80)
    train=cohort(78100000,500,{"old":base,**policies},audit=15)
    report("TRAIN_ONLY_EXACT",78100000,train)
    chosen=sorted(policies,key=lambda k:(-sum(train[k]),k))[:2]
    print("FROZEN_EXACT",chosen,flush=True)
    frozen={"old":base,**{name:policies[name] for name in
                           dict.fromkeys(chosen+["seat0_exact_win"])}}
    val=cohort(78200000,2500,frozen,audit=40)
    report("UNTOUCHED_EXACT",78200000,val)
    rep=cohort(78300000,2500,frozen,audit=40)
    report("REPLICATION_EXACT",78300000,rep)
    for name in frozen:
        if name!="old":
            x=val[name]+rep[name]
            y=val["old"]+rep["old"]
            print("COMBINED_EXACT",name,"new",sum(x),"old",sum(y),
                  "paired",paired(x,y),flush=True)
    print("COMPLETE EXACT",flush=True)


if __name__=="__main__":
    run()
