"""H364 FIVE: exact original-posterior two-seat table-flip escape from H216 local maxima.

The H216 original 30-card five-seat likelihood and 12-start coordinate
optimization are copied without changes up to best_actions. Only two
*additional* deterministic cross-seat table flips can be considered.
No live opponent private cards are queried. Frozen before results.
"""
import argparse
from collections import Counter, defaultdict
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
def h364_five_plan(public):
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
        return (), 0, (old_info[0], 0, 0, "H188_fallback", 0, 0, False, 0)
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

    # H364 new research: a two-player coordination barrier can defeat a
    # single-coordinate local search. Re-score ALL accepted changes over the
    # exact original-30-card posterior and never lower H216's objective.
    extra_eligible = nworlds <= 1200
    pair_flips = 0
    coupled_barrier_escapes = 0
    if extra_eligible:
        for _pair_pass in range(2):
            gains = defaultdict(int)
            influence = defaultdict(int)
            for indexes, weight in indexed:
                actions = world_actions(indexes, best_tables)
                prior_score = winner(tuple(actions))
                for seat in range(5):
                    ix = indexes[seat]
                    pair = options[seat][ix][0]
                    if pair[0] == pair[1]:
                        continue
                    change = list(actions)
                    change[seat] = pair[1-best_tables[seat][ix]]
                    key = (seat, ix)
                    gains[key] += weight*(winner(tuple(change))-prior_score)
                    influence[key] += weight
            if not gains:
                break
            # Reproducible bounded best local candidates. Ranking depends only
            # on public posterior and indexed hypothetical private pair TYPES.
            top = sorted(gains, key=lambda key:
                         (gains[key], influence[key], -key[0], -key[1]),
                         reverse=True)[:8]
            best_joint, best_extra = None, 0
            for offset, one in enumerate(top):
                for two in top[offset+1:]:
                    if one[0] == two[0]:
                        continue
                    best_tables[one[0]][one[1]] ^= 1
                    best_tables[two[0]][two[1]] ^= 1
                    candidate_score = score(best_tables)
                    best_tables[one[0]][one[1]] ^= 1
                    best_tables[two[0]][two[1]] ^= 1
                    if candidate_score-best_score > best_extra:
                        best_joint = (one,two)
                        best_extra = candidate_score-best_score
            if best_joint is None:
                break
            one, two = best_joint
            if gains[one] <= 0 and gains[two] <= 0:
                coupled_barrier_escapes += 1
            best_tables[one[0]][one[1]] ^= 1
            best_tables[two[0]][two[1]] ^= 1
            before = best_score
            best_score = score(best_tables)
            if best_score <= before:
                raise AssertionError("H364 non-strict two-coordinate improvement")
            best_tables = optimize(best_tables, (0,1,2,3,4))
            best_tables = optimize(best_tables, (4,3,2,1,0))
            best_score = score(best_tables)
            if best_score <= before:
                raise AssertionError("H364 coordinate refinement reduced score")
            pair_flips += 1

    changes = sum(best_tables[s][i] != baseline[s][i]
                  for s in range(5) for i, (pair, _act) in enumerate(options[s])
                  if pair[0] != pair[1])
    tables = tuple({pair: pair[best_tables[seat][ix]]
                    for ix, (pair, _old) in enumerate(opts)}
                   for seat, opts in enumerate(options))
    return tables, mass, (nworlds, old_score, best_score, best_name, changes, pair_flips, extra_eligible, coupled_barrier_escapes)


@dataclass(frozen=True)
class H364FivePairFlip:
    def __call__(self, hand, target, history, seat, rng):
        baseline = CountCertificateCharter(5, MODE)(
            hand, target, history, seat, rng)
        if len(history) != 4 or len(hand) != 2:
            return baseline
        tables, _mass, _stats = h364_five_plan(tuple(history))
        if not tables:
            return baseline
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H216 true private pair excluded",seat,own))
        action = tables[seat][own]
        if action not in hand:
            raise AssertionError("nonphysical H216 action")
        return action



# The real original physical paired evaluation is deliberately separate from
# the hypothetical public posterior used to construct each seat's instructions.
import json
from h216_five_portfolio import H216FivePortfolio, h216_five_plan

STARTS_H364 = (19161000000, 19162000000)
GAMES_H364 = 300


def h364_exact_p(rescues, regressions):
    from math import comb
    total = rescues+regressions
    if total == 0:
        return 1.
    return min(1., 2*sum(comb(total,i) for i in
               range(min(rescues,regressions)+1))/2**total)


def h364_cohort(start, games=GAMES_H364, audit=GAMES_H364):
    if start not in STARTS_H364 or not 2 <= games <= GAMES_H364 or not 0 <= audit <= games:
        raise ValueError("H364 only frozen disjoint five-player development cohorts")
    arms = {"H216": H216FivePortfolio(), "H364": H364FivePairFlip()}
    tally = Counter()
    examples = {}
    for idx in range(games):
        seed = start + idx
        physical = deal(5, Random(seed))
        assert tuple(map(len, physical)) == (6,6,6,6,6)
        assert Counter(v for h in physical for v in h) == Counter({v:3 for v in range(1,11)})
        results={}
        histories={}
        for name, policy in arms.items():
            won, history = play(physical,policy,Random(seed+10000000),
                                cards_per_turn=1,trace=True)
            if not won:
                assert len(history) == 6
            if idx < audit:
                assert (independent_replay(physical,history)>10) == won
            assert all(tuple(s for s,_ in moves)==tuple(range(5))
                       for _t,moves,_after in history)
            tally[name+"_wins"] += int(won)
            results[name] = won
            histories[name] = history
        old, new = histories["H216"], histories["H364"]
        if old[:4] != new[:4]:
            raise AssertionError(("H364 changed previous four public rounds",seed))
        if len(new)>4:
            public = tuple(new[:4])
            old_tables,old_mass,old_stats = h216_five_plan(public)
            new_tables,new_mass,new_stats = h364_five_plan(public)
            if old_mass != new_mass or old_stats[0] != new_stats[0]:
                raise AssertionError("H364 original 30-card posterior changed")
            if new_stats[2] < old_stats[2]:
                raise AssertionError(("H364 posterior expected gain decreased",seed))
            tally["terminal_prefixes"] += 1
            tally["eligible_1200"] += int(new_stats[6])
            tally["strict_posterior_improvement"] += int(new_stats[2]>old_stats[2])
            tally["paired_flips"] += new_stats[5]
            tally["coupled_barrier_escapes"] += new_stats[7]
            tally["weighted_gain"] += new_stats[2]-old_stats[2]
            if new_stats[2] > old_stats[2]:
                examples.setdefault("posterior_improved",seed)
            if not new_tables:
                # H188/H216 intentionally fall back when a required rank has
                # already been exhausted or the target has passed ten.
                # The two policies share the same fallback charter.
                assert not old_tables
                assert new_stats[2] == old_stats[2] == 0
                assert old[4:] == new[4:]
                tally["fallback_terminal_prefixes"] += 1
            if idx < audit and new_tables:
                remaining = [list(h) for h in physical]
                for _before,moves,_after in public:
                    for seat,rank in moves:
                        remaining[seat].remove(rank)
                for seat,hand in enumerate(remaining):
                    own=tuple(sorted(hand))
                    assert len(own)==2
                    assert own in new_tables[seat]
                    assert new_tables[seat][own] in own
                    assert dict(new[4][1])[seat] == new_tables[seat][own]
        if results["H364"] and not results["H216"]:
            tally["rescues"]+=1
            examples.setdefault("rescue",seed)
        if results["H216"] and not results["H364"]:
            tally["regressions"]+=1
            examples.setdefault("regression",seed)
        if (idx+1)%50==0:
            print("H364_PROGRESS",start,idx+1,
                  {name:tally[name+"_wins"] for name in arms},flush=True)
    result={"start":start,"games":games,
            "rules":"FIVE original 30 physical cards, six full one-card rounds",
            "all_physical_replayed":audit==games,
            "no_live_hidden_hand_leak":True,
            "no_untouched_holdouts":True,
            "stats":dict(sorted(tally.items())),
            "exact_p":h364_exact_p(tally["rescues"],tally["regressions"]),
            "witnesses":examples}
    print("H364_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int,choices=STARTS_H364)
    ap.add_argument("games",nargs="?",type=int,default=GAMES_H364)
    ap.add_argument("--audit",type=int,default=GAMES_H364)
    args=ap.parse_args()
    h364_cohort(args.start,args.games,args.audit)
