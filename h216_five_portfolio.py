"""H216 FIVE: same H188 30-card prior, expanded public team terminal portfolio.

The terminal policy is a preagreed deterministic function of attributable PUBLIC
history and each agent's OWN pair. All other hands in possible initial-deal
worlds are hypothetical posterior states, never accessed from the real deal.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import factorial, prod
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from game import deal, play
from h186_count_certificate_standard import CountCertificateCharter
from h188_count_five import H188CountFive, h188_count_five_plan
from h202_zero_claim_rescue_standard import paired_p

MODE = "count_rotate_certificate"
CAP = 5000
SEEDS = (1341500000, 1342500000)
COUNT = 400


@lru_cache(maxsize=96)
def h216_five_plan(public):
    """(five public tables, original posterior mass, diagnostics).

    Diagnostics: (worlds, old_score, best_score, winner-start, changed-types).
    Score is a physical initial-deal weighted integer, not a future outcome.
    """
    public = tuple(public)
    old_tables, old_mass, old_info = h188_count_five_plan(
        public, MODE, CAP, 2)
    if len(public) != 4 or any(tuple(p for p, _v in moves) != (0, 1, 2, 3, 4)
                                for _t, moves, _after in public):
        raise ValueError("H216 requires FOUR attributable FIVE rounds")
    if not old_tables:
        return (), 0, (old_info[0], 0, 0, "H188_fallback", 0)
    target = public[-1][2]
    shown = Counter(v for _t, moves, _a in public for _p, v in moves)
    remaining = tuple(3-shown[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 10:
        raise ValueError("invalid physical original residual deck")
    pool = [v for v in range(1, 11) for _ in range(remaining[v-1])]
    possibilities = candidate_pairs(pool)
    base = CountCertificateCharter(5, MODE)
    prior = [Counter(v for _t, moves, _a in public for p, v in moves
                     if p == seat) for seat in range(5)]
    options = []
    denominators = []
    for seat in range(5):
        local = []
        divisors = []
        for pair in possibilities:
            if not prior_play_compatible(base, pair, public, seat):
                continue
            action = base(pair, target, public, seat, Random(0))
            if action not in pair:
                raise AssertionError("illegal hypothetical H216 baseline action")
            local.append((pair, pair.index(action)))
            divisors.append(prod(factorial(prior[seat][v] + pair.count(v))
                                 for v in range(1, 11)))
        if not local:
            raise AssertionError("incompatible original-deal FIVE seat")
        options.append(tuple(local))
        denominators.append(tuple(divisors))
    @lru_cache(maxsize=None)
    def count_worlds(seat, left):
        if seat == 5:
            return int(not any(left))
        total = 0
        for pair, _pick in options[seat]:
            a, b = pair[0]-1, pair[1]-1
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            total += count_worlds(seat+1, tuple(nxt))
        return total
    nworlds = count_worlds(0, remaining)
    if nworlds != old_info[0] or nworlds > CAP or nworlds == 0:
        raise AssertionError(("H216 old world certificate mismatch",
                              nworlds, old_info))
    indexed = []
    picked = [0]*5
    def enumerate_worlds(seat, left, denominator):
        if seat == 5:
            if any(left):
                raise AssertionError("nonempty residual")
            numerator = 6**10
            if numerator % denominator:
                raise AssertionError("nonintegral physical world weight")
            indexed.append((tuple(picked), numerator//denominator))
            return
        for idx, (pair, _action) in enumerate(options[seat]):
            a, b = pair[0]-1, pair[1]-1
            if left[a] < (2 if a == b else 1) or left[b] < 1:
                continue
            nxt = list(left)
            nxt[a] -= 1
            nxt[b] -= 1
            picked[seat] = idx
            enumerate_worlds(seat+1, tuple(nxt),
                             denominator*denominators[seat][idx])
    enumerate_worlds(0, remaining, 1)
    if len(indexed) != nworlds:
        raise AssertionError("enumerated world count mismatch")
    mass = sum(w for _idx, w in indexed)
    if mass != old_mass or not 0 < mass <= factorial(30)//factorial(6)**5:
        raise AssertionError("H216 old mass changed")

    @lru_cache(maxsize=65536)
    def winner(actions):
        counts = [0]*10
        for v in actions:
            counts[v-1] += 1
        return int(win_from_fourth(target, tuple(counts), remaining))
    baseline = [[pair.index(old_tables[seat][pair]) for pair, _act in options[seat]]
                for seat in range(5)]
    def world_actions(indexes, tables):
        return [options[s][indexes[s]][0][tables[s][indexes[s]]]
                for s in range(5)]
    def score(tables):
        return sum(w*winner(tuple(world_actions(idx, tables)))
                   for idx, w in indexed)
    def optimize(tables, order):
        for _sweep in range(4):
            flips = 0
            for seat in order:
                gains = [0]*len(options[seat])
                for idxs, wt in indexed:
                    ix = idxs[seat]
                    pair, _original = options[seat][ix]
                    if pair[0] == pair[1]:
                        continue
                    actions = world_actions(idxs, tables)
                    old_score = winner(tuple(actions))
                    actions[seat] = pair[1-tables[seat][ix]]
                    gains[ix] += wt*(winner(tuple(actions))-old_score)
                for ix, gain in enumerate(gains):
                    if gain > 0:
                        tables[seat][ix] = 1-tables[seat][ix]
                        flips += 1
            if not flips:
                break
        return tables
    def start_tables(start):
        if start == "baseline":
            return [list(row) for row in baseline]
        if start == "low":
            return [[0 for _ in opts] for opts in options]
        if start == "high":
            return [[1 for _ in opts] for opts in options]
        if start == "inverse":
            return [[1-x for x in row] for row in baseline]
        if start == "even_high":
            return [[int(seat%2 == 0) for _ in opts]
                    for seat, opts in enumerate(options)]
        if start == "odd_high":
            return [[int(seat%2 == 1) for _ in opts]
                    for seat, opts in enumerate(options)]
        raise ValueError("unregistered H216 starts")
    old_score = score(baseline)
    if old_score != old_info[2]:
        raise AssertionError(("H216 expected score mismatch",old_score,old_info))
    best_score, best_tables, best_name = old_score, [list(row) for row in baseline], "H188"
    for start in ("baseline", "low", "high", "inverse", "even_high", "odd_high"):
        for order in ((0, 1, 2, 3, 4), (4, 3, 2, 1, 0)):
            trial = optimize(start_tables(start), order)
            candidate_score = score(trial)
            if candidate_score > best_score:
                best_score = candidate_score
                best_tables = trial
                best_name = start+"_"+str(order[0])
    if not 0 <= old_score <= best_score <= mass:
        raise AssertionError("H216 expected value dominance violated")
    changes = sum(best_tables[s][i] != baseline[s][i]
                  for s in range(5) for i, (pair, _act) in enumerate(options[s])
                  if pair[0] != pair[1])
    tables = tuple({pair: pair[best_tables[seat][ix]]
                    for ix, (pair, _old) in enumerate(opts)}
                   for seat, opts in enumerate(options))
    return tables, mass, (nworlds, old_score, best_score, best_name, changes)


@dataclass(frozen=True)
class H216FivePortfolio:
    def __call__(self, hand, target, history, seat, rng):
        baseline = CountCertificateCharter(5, MODE)(
            hand, target, history, seat, rng)
        if len(history) != 4 or len(hand) != 2:
            return baseline
        tables, _mass, _stats = h216_five_plan(tuple(history))
        if not tables:
            return baseline
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H216 true private pair excluded",seat,own))
        action = tables[seat][own]
        if action not in hand:
            raise AssertionError("nonphysical H216 action")
        return action


def cohort(start, count=COUNT, audit=5):
    if start not in SEEDS or not 2 <= count <= COUNT or not 0 <= audit <= count:
        raise ValueError("H216 predeclared separate FIVE cohorts only")
    arms = {"H188": H188CountFive(), "H216": H216FivePortfolio()}
    victories = {name: bytearray(count) for name in arms}
    strict = changed = fallback = 0
    gain = 0.0
    witnesses = {}
    for k in range(count):
        seed = start+k
        physical = deal(5,Random(seed))
        assert tuple(map(len,physical)) == (6,)*5
        traces = {}
        for name, policy in arms.items():
            won, history = play(physical, policy,
                                 Random(seed+10000000),trace=True,
                                 cards_per_turn=1)
            victories[name][k] = int(won)
            traces[name] = history
            if k < audit or name == "H216":
                assert (independent_replay(physical,history)>10)==won
                assert all(tuple(s for s,_v in moves)==tuple(range(5))
                           for _t,moves,_a in history)
        if traces["H188"][:4] != traces["H216"][:4]:
            raise AssertionError("H216 changed established FOUR-round opening")
        if len(traces["H188"]) > 4:
            public = traces["H188"][:4]
            tables, mass, (n, old, best, tag, changes) = h216_five_plan(public)
            if tables:
                strict += int(best>old)
                gain += (best-old)/mass
                if k<audit:
                    remain = [list(h) for h in physical]
                    for _t, moves, _a in public:
                        for seat, value in moves:
                            remain[seat].remove(value)
                    for seat in range(5):
                        own = tuple(sorted(remain[seat]))
                        assert own in tables[seat]
                        assert dict(traces["H216"][4][1])[seat]==tables[seat][own]
            else:
                fallback += 1
        changed += int(traces["H188"]!=traces["H216"])
        if victories["H216"][k] and not victories["H188"][k]:
            witnesses.setdefault("rescue",seed)
        if victories["H188"][k] and not victories["H216"][k]:
            witnesses.setdefault("regression",seed)
        if (k+1)%100==0:
            print("H216_PROGRESS",start,k+1,{n:sum(v) for n,v in victories.items()},
                  flush=True)
    rescues = sum(int(b and not a) for a,b in zip(
        victories["H188"],victories["H216"]))
    losses = sum(int(a and not b) for a,b in zip(
        victories["H188"],victories["H216"]))
    print("H216_COMPLETE",start,count,"wins",
          {name:sum(vals) for name,vals in victories.items()},
          "rescues",rescues,"regressions",losses,
          "exact_p",paired_p(rescues,losses),"strict_exact_gain",strict,
          "eligible_fallbacks",fallback,"changed_histories",changed,
          "mean_exact_conditional_gain_pp",100*gain/count,
          "witnesses",witnesses,flush=True)
    return victories


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=SEEDS)
    p.add_argument("count",type=int,nargs="?",default=COUNT)
    x=p.parse_args()
    cohort(x.start,x.count)
