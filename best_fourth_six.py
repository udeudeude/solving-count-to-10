"""SIX standard: exact common-public selection of the fourth Bayesian responder.

The selected three-seat public plan stays fixed. For EVERY remaining seat,
publicly average its optimal PRIVATE pair-contingent marginal rescue value
over all physically compatible hidden deals; select the seat with the largest
expected improvement. Every decision uses public transcript and own hand only.
The previously verified FourthMetaSix seat is always included as an option.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from math import comb, sqrt
from random import Random
import sys

from evolved_codebook import BookSix
from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from fourth_meta_six import FourthMetaSix, fourth_public_seat
from final_round_reservation import independent_replay
from public_meta_team_six import BestPublicNominationSix, best_public_nomination
from dynamic_role_team_six import paired
from game import deal, play


@lru_cache(maxsize=96)
def public_best_fourth(history, base=None):
    """Return (public seat, its hypothetical pair->action map, diagnostics).

    diagnostics = (winning_mass_with_selected_role,
                   winning_mass_with_old_clock_role, public_mass,
                   ((seat, exact_marginal_gain), ...)).
    Every numerator uses the SAME exact physically weighted prior.
    """
    if len(history) != 3:
        raise ValueError("requires three complete public rounds")
    book = BookSix() if base is None else base
    _, team_seats, team, d = best_public_nomination(history, base=book)
    target = history[-1][2]
    first = (target-1) % 6
    old_seat = next((first+i) % 6 for i in range(6)
                    if (first+i) % 6 not in team_seats)
    if not d[1]:
        return old_seat, {}, (0, 0, 0, ())
    eligible = (old_seat,) + tuple(p for p in range(6)
                                  if p not in team_seats and p != old_seat)
    if len(eligible) != 3:
        raise AssertionError("fourth seat overlaps selected three-seat team")
    discarded = Counter(v for _, moves, _ in history for _, v in moves)
    remaining = tuple(3-discarded[v] for v in range(1, 11))
    pool = [v for v in range(1, 11) for _ in range(remaining[v-1])]
    pairs = candidate_pairs(pool)

    options = []
    for p in range(6):
        candidates = []
        for pair in pairs:
            if not prior_play_compatible(book, pair, history, p):
                continue
            regular = book(pair, target, history, p, Random(0))
            # Some locally compatible pairs have zero global physical mass.
            # Their absence from the team map is therefore legitimate.
            move = team[p].get(pair, regular) if p in team_seats else regular
            if move not in pair:
                raise AssertionError("hypothetical private choice illegal")
            candidates.append((pair, move))
        if not candidates:
            raise AssertionError("no locally compatible pair")
        options.append(candidates)

    # A single complete-world traversal accumulates the two action scores
    # for every own-pair type of EACH of the three candidate fourth seats.
    scores = defaultdict(lambda: [0, 0, 0])
    owned = [None]*6
    chosen = [0]*6
    cached = {}
    mass = 0

    def win(counts):
        if counts not in cached:
            cached[counts] = int(win_from_fourth(target, counts, remaining))
        return cached[counts]

    def visit(p, left, weight):
        nonlocal mass
        if p == 6:
            if any(left):
                return
            mass += weight
            counts = [0]*10
            for v in chosen:
                counts[v-1] += 1
            default = win(tuple(counts))
            for player in eligible:
                pair = owned[player]
                bucket = scores[(player, pair)]
                bucket[2] += weight
                for i, action in enumerate(pair):
                    if action == chosen[player]:
                        result = default
                    else:
                        trial = list(counts)
                        trial[chosen[player]-1] -= 1
                        trial[action-1] += 1
                        result = win(tuple(trial))
                    bucket[i] += weight*result
            return
        for pair, action in options[p]:
            x, y = pair[0]-1, pair[1]-1
            if left[x] < (2 if x == y else 1) or left[y] < 1:
                continue
            ways = comb(left[x], 2) if x == y else left[x]*left[y]
            nxt = list(left)
            nxt[x] -= 1
            nxt[y] -= 1
            owned[p], chosen[p] = pair, action
            visit(p+1, tuple(nxt), weight*ways)

    visit(0, remaining, 1)
    if mass != d[1]:
        raise AssertionError(("physical world normalization", mass, d[1]))

    gains, plans = {}, {}
    for p in eligible:
        norm = base_score = gain = 0
        lookup = {}
        for (seat, pair), (a, b, weight) in scores.items():
            if seat != p:
                continue
            norm += weight
            old_action = book(pair, target, history, p, Random(0))
            old_index = pair.index(old_action)
            old_value = (a, b)[old_index]
            base_score += old_value
            best_index = int(b > a) if a != b else old_index
            best_action = pair[best_index]
            lookup[pair] = best_action
            gain += (a, b)[best_index] - old_value
        if norm != mass or base_score != d[0] or gain < 0:
            raise AssertionError(("role baseline/normalization", p,
                                  norm, mass, base_score, d[0], gain))
        gains[p], plans[p] = gain, lookup
    # Clock first: exact ties preserve the prior FourthMetaSix nominee.
    winner = max(eligible, key=lambda p: gains[p])
    diag = (d[0]+gains[winner], d[0]+gains[old_seat], mass,
            tuple((p, gains[p]) for p in eligible))
    if diag[0] < diag[1]:
        raise AssertionError("publicly optimal selection lost expected value")
    return winner, plans[winner], diag


@dataclass(frozen=True)
class BestValueFourthSix:
    base: object = BookSix()

    def __post_init__(self):
        if self.base != BookSix():
            raise ValueError("this posterior assumes the exact BookSix opening")

    def __call__(self, hand, target, history, player, rng):
        old = BestPublicNominationSix()(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2 or hand[0] == hand[1]:
            return old
        discarded = Counter(v for _, moves, _ in history for _, v in moves)
        if any(discarded[v] == 3 for v in range(target, 11)):
            return old
        nominee, actions, _ = public_best_fourth(history)
        if player != nominee:
            return old
        pair = tuple(sorted(hand))
        if pair not in actions:
            raise AssertionError("actual own pair absent from public plan")
        return actions[pair]


def development_cohort(start, n, audit=8):
    outcomes = {name:bytearray(n) for name in ("clock","public_value")}
    gains, changed = [], 0
    first = {}
    for i in range(n):
        seed=start+i
        hands=deal(6, Random(seed))
        old, trace = play(hands, FourthMetaSix(),
                          Random(seed+10_000_000), trace=True, cards_per_turn=1)
        if i < audit:
            assert (independent_replay(hands, trace)>10) == old
        if i < audit:
            new, trace_new = play(hands, BestValueFourthSix(),
                                  Random(seed+10_000_000),trace=True,
                                  cards_per_turn=1)
            assert (independent_replay(hands, trace_new)>10) == new
            assert trace[:3] == trace_new[:3]
            assert all(len(moves)==6 for _,moves,_ in trace_new)
        else:
            new=play(hands, BestValueFourthSix(),
                     Random(seed+10_000_000),cards_per_turn=1)
        outcomes["clock"][i], outcomes["public_value"][i] = old, new
        if new != old:
            first.setdefault(bool(new), seed)
        if len(trace)>=3 and trace[2][2]<=10:
            seat,_,d=public_best_fourth(trace[:3])
            gains.append((d[0]-d[1])/d[2] if d[2] else 0)
            changed += int(seat != fourth_public_seat(trace[:3]))
        else:
            gains.append(0)
    r,l,delta,half=paired(outcomes["public_value"],outcomes["clock"])
    m=sum(gains)/n
    v=sum((x-m)**2 for x in gains)/(n-1)
    print("PUBLIC_VALUE_FOURTH",start,n,
          "clock_wins",sum(outcomes["clock"]),
          "value_wins",sum(outcomes["public_value"]),
          "rescues",r,"regressions",l,
          "paired_gain_pp",round(delta,6),
          "paired_95half_pp",round(half,6),
          "expected_gain_pp",round(100*m,6),
          "expected_95half_pp",round(196*sqrt(v/n),6),
          "changed_seats",changed,
          "rescue_seed",first.get(True),
          "regression_seed",first.get(False),flush=True)
    return outcomes


if __name__=="__main__":
    development_cohort(int(sys.argv[1]) if len(sys.argv)>1 else 97900000,
                       int(sys.argv[2]) if len(sys.argv)>2 else 40)
