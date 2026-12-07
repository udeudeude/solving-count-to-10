"""H215 FOUR: multistart public terminal codebooks, SAME opening/prior as H189.

Only public attributable history and a seat's own remaining pair select its
action. Imagined coordinate passes are computations BEFORE simultaneous play.
All hypothetical world enumeration is from original 8/8/7/7 physical deals.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random
import argparse

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible, subtract, weight_of_world, winner
from h186_count_certificate_standard import CountCertificateCharter
from h189_count_four import H189CountFour, h189_count_four_plan
from h202_zero_claim_rescue_standard import paired_p

MODE = "count_rotate_certificate"
SEEDS = (1331400000, 1332400000)
COUNT = 400


@lru_cache(maxsize=128)
def h215_four_plan(public):
    """Return public tables, (worlds,mass,old_score,best_score,start,changes).

    The original H189 codebook is explicitly in the search space.
    The max-score certificate holds on this exact H189-compatible posterior,
    not necessarily on every actual deal or under a modified opening.
    """
    public = tuple(public)
    old_tables, old_info = h189_count_four_plan(public, MODE, 2)
    if len(public) != 6 or any(tuple(p for p, _v in moves) != (0, 1, 2, 3)
                                for _before, moves, _after in public):
        raise ValueError("H215 requires six attributable FOUR rounds")
    shown = Counter(v for _before, moves, _after in public
                    for _p, v in moves)
    remaining = tuple(3 - shown[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != 6:
        raise ValueError("invalid six-card original residual deck")
    base = CountCertificateCharter(4, MODE)
    pairs = tuple(h for h in combinations_with_replacement(range(1, 11), 2)
                  if subtract(remaining, h) is not None)
    singles = tuple((v,) for v in range(1, 11) if remaining[v-1])
    allowed = tuple(tuple(h for h in (pairs if seat < 2 else singles)
                          if compatible(public, seat, h, base))
                    for seat in range(4))
    if any(not x for x in allowed):
        raise AssertionError("H215 excluded every real hand for a seat")

    worlds = []
    for h0 in allowed[0]:
        left0 = subtract(remaining, h0)
        for h1 in allowed[1]:
            left1 = subtract(left0, h1)
            if left1 is None:
                continue
            for h2 in allowed[2]:
                left2 = subtract(left1, h2)
                if left2 is None:
                    continue
                for h3 in allowed[3]:
                    left3 = subtract(left2, h3)
                    if left3 is None or any(left3):
                        continue
                    hands = (h0, h1, h2, h3)
                    weight = weight_of_world(public, hands, remaining, "initial")
                    outcomes = tuple(winner(public[-1][2], *hands, a, b)
                                     for a in h0 for b in h1)
                    if weight <= 0 or len(outcomes) != 4:
                        raise AssertionError("bad ORIGINAL-deal world")
                    worlds.append((h0, h1, weight, outcomes))
    if not worlds:
        raise AssertionError("no H215 original-deal compatible worlds")
    types = {seat: sorted({w[seat] for w in worlds}) for seat in (0, 1)}
    baseline = {seat: {hand: (0 if hand[0] == old_tables[seat][hand] else 1)
                       for hand in types[seat]} for seat in (0, 1)}
    by_hand = {seat: defaultdict(list) for seat in (0, 1)}
    for w in worlds:
        by_hand[0][w[0]].append(w)
        by_hand[1][w[1]].append(w)

    def score(actions):
        return sum(weight * payoff[2*actions[0][h0]+actions[1][h1]]
                   for h0, h1, weight, payoff in worlds)

    def improve(actions, order):
        for _sweep in range(4):
            flipped = False
            for seat in order:
                for hand in types[seat]:
                    if hand[0] == hand[1]:
                        continue
                    scores = [0, 0]
                    for h0, h1, weight, payoff in by_hand[seat][hand]:
                        other = actions[1-seat][h1 if seat == 0 else h0]
                        if seat == 0:
                            scores[0] += weight * payoff[other]
                            scores[1] += weight * payoff[2+other]
                        else:
                            scores[0] += weight * payoff[2*other]
                            scores[1] += weight * payoff[2*other+1]
                    old = actions[seat][hand]
                    if scores[0] != scores[1]:
                        best = int(scores[1] > scores[0])
                        if best != old:
                            actions[seat][hand] = best
                            flipped = True
            if not flipped:
                break
        return actions

    def start_actions(start):
        if start == "low":
            return {s: {h: 0 for h in types[s]} for s in (0, 1)}
        if start == "high":
            return {s: {h: 1 for h in types[s]} for s in (0, 1)}
        if start == "inverse":
            return {s: {h: 1-baseline[s][h] for h in types[s]}
                    for s in (0, 1)}
        if start == "low_high":
            return {s: {h: s for h in types[s]} for s in (0, 1)}
        if start == "high_low":
            return {s: {h: 1-s for h in types[s]} for s in (0, 1)}
        raise ValueError("unregistered portfolio start")

    old_score = score(baseline)
    if old_score != old_info[1]:
        raise AssertionError(("H189 score disagreement", old_score, old_info))
    best_actions = {s: dict(baseline[s]) for s in (0, 1)}
    best_score, best_start = old_score, "H189"
    for start in ("low", "high", "inverse", "low_high", "high_low"):
        for order in ((0, 1), (1, 0)):
            candidate = improve(start_actions(start), order)
            cand_score = score(candidate)
            if cand_score > best_score:
                best_score = cand_score
                best_start = start + "_" + "".join(map(str, order))
                best_actions = candidate
    mass = sum(w[2] for w in worlds)
    if not (0 <= old_score <= best_score <= mass):
        raise AssertionError("posterior portfolio is not conditionally dominant")
    changes = sum(best_actions[s][h] != baseline[s][h]
                  for s in (0, 1) for h in types[s] if h[0] != h[1])
    return ({s: {h: h[best_actions[s][h]] for h in types[s]} for s in (0, 1)},
            (len(worlds), mass, old_score, best_score, best_start, changes))


@dataclass(frozen=True)
class H215FourPortfolio:
    def __call__(self, hand, target, history, seat, rng):
        # Deliberately EXACT H189 opening, unchanged for first six rounds.
        if len(history) != 6 or seat not in (0, 1) or len(hand) != 2:
            return CountCertificateCharter(4, MODE)(hand, target, history, seat, rng)
        table, _stats = h215_four_plan(tuple(history))
        own = tuple(sorted(hand))
        if own not in table[seat]:
            raise AssertionError(("true H215 physical pair excluded", seat, own))
        action = table[seat][own]
        if action not in hand:
            raise AssertionError("nonphysical H215 action")
        return action


def cohort(start, count=COUNT, audit=8):
    if start not in SEEDS or not 2 <= count <= COUNT or not 0 <= audit <= count:
        raise ValueError("H215 frozen independent cohorts only")
    arms = {"H189": H189CountFour(MODE, 2), "H215": H215FourPortfolio()}
    wins = {name: bytearray(count) for name in arms}
    found = {}
    strict_gain = changed = 0
    expected_gain_sum = 0.0
    for k in range(count):
        seed = start + k
        physical = deal(4, Random(seed))
        if tuple(map(len, physical)) != (8, 8, 7, 7):
            raise AssertionError("original FOUR hand sizing changed")
        traces = {}
        for name, policy in arms.items():
            won, trace = play(physical, policy, Random(seed+10000000),
                              cards_per_turn=1, trace=True)
            traces[name] = trace
            wins[name][k] = int(won)
            if k < audit or name == "H215":
                if (independent_replay(physical, trace) > 10) != won:
                    raise AssertionError("independent physical replay mismatch")
                for round_num, (_t, moves, _after) in enumerate(trace):
                    expect = (0, 1, 2, 3) if round_num < 7 else (0, 1)
                    if tuple(p for p, _v in moves) != expect:
                        raise AssertionError("original attributable seat order")
        if traces["H189"][:6] != traces["H215"][:6]:
            raise AssertionError("H215 changed frozen opening")
        if len(traces["H189"]) > 6:
            public = traces["H189"][:6]
            tables, (nw, mass, old, best, _start, flips) = h215_four_plan(public)
            if not (nw >= 1 and 0 <= old <= best <= mass):
                raise AssertionError("H215 expected score certificate invalid")
            strict_gain += int(best > old)
            expected_gain_sum += (best-old)/mass
            if k < audit:
                left = [list(h) for h in physical]
                for _before, moves, _after in public:
                    for seat, value in moves:
                        left[seat].remove(value)
                for seat in (0, 1):
                    pair = tuple(sorted(left[seat]))
                    if pair not in tables[seat]:
                        raise AssertionError("actual pair missing from H215 prior")
                    if dict(traces["H215"][6][1])[seat] != tables[seat][pair]:
                        raise AssertionError("H215 live/private table mismatch")
        changed += int(traces["H189"] != traces["H215"])
        if wins["H215"][k] and not wins["H189"][k]:
            found.setdefault("rescue", seed)
        if wins["H189"][k] and not wins["H215"][k]:
            found.setdefault("regression", seed)
        if (k+1) % 100 == 0:
            print("H215_PROGRESS", start, k+1,
                  {name: sum(x) for name, x in wins.items()}, flush=True)
    rescue = sum(1 for x, y in zip(wins["H189"], wins["H215"])
                 if y and not x)
    loss = sum(1 for x, y in zip(wins["H189"], wins["H215"])
               if x and not y)
    print("H215_COMPLETE", start, count, "victories",
          {name: sum(x) for name, x in wins.items()},
          "rescues", rescue, "regressions", loss, "paired_p", paired_p(rescue, loss),
          "strict_exact_expected_gain", strict_gain, "changed_histories", changed,
          "mean_exact_conditional_gain_pp", 100*expected_gain_sum/count,
          "witnesses", found, flush=True)
    return wins


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int, choices=SEEDS)
    parser.add_argument("count", type=int, nargs="?", default=COUNT)
    args = parser.parse_args()
    cohort(args.start, args.count)
