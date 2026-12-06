"""H137: offline causal anatomy of PUBLIC fatal-rank exhaustion.

This is NOT A PLAYABLE POLICY. It inspects all players' real hands to ask an
offline counterfactual question: keeping the other actual public plays fixed
at the first fatal round, could changing one (or two) players' selected cards
have prevented ALL public rank-exhaustion certificates at that round?

Averting a certificate is only a NECESSARY opening repair, NOT proof of a
future win. In particular, the alternative picks and their seats may depend
on hidden opponent cards; no such information is fed into live policies.
"""
import argparse
from collections import Counter
from itertools import combinations, product
from random import Random

from game import deal, play
from h134_prefix_ceiling_standard import CUT, advance, common_prefix
from standard_champions import champion_standard, pre_h141_five
from final_round_reservation import independent_replay


def public_death(before, prior, moves):
    """Return (after, dead ranks) for one simultaneous attributed round."""
    after = advance(before, (v for _p, v in moves))
    new = prior + Counter(v for _p, v in moves)
    return after, tuple(v for v in range(after, 11) if new[v] == 3)


def first_fatal_round(history):
    """Return first (zero-based round, newly fatal ranks) or None."""
    prior = Counter()
    for i, (before, moves, after) in enumerate(history):
        predicted, dead = public_death(before, prior, moves)
        assert predicted == after
        if dead:
            return i, dead
        prior.update(v for _p, v in moves)
    return None


def beginning_hands(initial, prefix, round_index):
    """Offline reconstruction; NEVER an input to an acting player's policy."""
    hands = [list(h) for h in initial]
    for _before, moves, _after in prefix[:round_index]:
        for seat, val in moves:
            hands[seat].remove(val)
    return tuple(tuple(h) for h in hands)


def intervention_degree(initial, prefix):
    """Minimal change count in {1,2,>=3} avoiding the first public death.

    Keep every other actual seat's choice fixed; require every replacement to
    be in that seat's hand at the beginning of that simultaneous round.
    A repair may change the count target; check death only AFTER that new
    round's true, simultaneous unique-card transition.
    """
    fatal = first_fatal_round(prefix)
    if fatal is None:
        return None
    index, deaths = fatal
    before, original, _after = prefix[index]
    prior = Counter(v for _t, moves, _a in prefix[:index]
                    for _p, v in moves)
    hands = beginning_hands(initial, prefix, index)
    choices = dict(original)
    assert all(choices[p] in hands[p] for p in choices)
    after, original_deaths = public_death(before, prior, original)
    assert set(original_deaths) == set(deaths)
    by_seat = {}
    for seat, old in original:
        by_seat[seat] = sorted(set(hands[seat]) - {old})

    def avoids(changes):
        simulated = tuple((seat, changes.get(seat, old)) for seat, old in original)
        _target, doomed = public_death(before, prior, simulated)
        return not doomed

    one = []
    for seat in choices:
        for alternative in by_seat[seat]:
            if avoids({seat: alternative}):
                one.append((seat, alternative))
    if one:
        return 1, (one[0],), len(one), deaths

    two = []
    for s0, s1 in combinations(choices, 2):
        for a, b in product(by_seat[s0], by_seat[s1]):
            if avoids({s0: a, s1: b}):
                two.append(((s0, a), (s1, b)))
    if two:
        return 2, two[0], len(two), deaths
    return 3, (), 0, deaths


def cohort(players, start, n, audit=30):
    if players not in CUT or n < 2 or not 0 <= audit <= n:
        raise ValueError("Only primary one-card STANDARD 4/5/6")
    counts, witness = Counter(), {}
    for i in range(n):
        seed = start+i
        hands = deal(players, Random(seed))
        _target, opening, _residual = common_prefix(hands, players, seed)
        fatal = first_fatal_round(opening)
        if i < audit:
            actual, trace = play(hands, (pre_h141_five() if players==5 else champion_standard(players)),
                                 Random(seed+10000000), trace=True,
                                 cards_per_turn=1)
            assert trace[:len(opening)] == opening
            assert (independent_replay(hands, trace) > 10) == actual
        counts["deals"] += 1
        if fatal is None:
            counts["no_public_death"] += 1
            continue
        r, deaths = fatal
        degree, example, alternatives, _ = intervention_degree(hands, opening)
        assert degree in (1,2,3)
        original = opening[r][1]
        previous = Counter(v for _t, moves, _a in opening[:r] for _p, v in moves)
        counts["fatal"] += 1
        counts["death_round_"+str(r+1)] += 1
        counts["minimal_changes_"+str(degree if degree < 3 else "3plus")] += 1
        counts["simultaneously_dead_rank_count_"+str(len(deaths))] += 1
        for v in deaths:
            newly_played = sum(val == v for _seat, val in original)
            assert previous[v] + newly_played == 3
            counts["fatal_rank_contributors_"+str(newly_played)] += 1
        if len(deaths) > 1:
            witness.setdefault("multiple_dead_ranks", seed)
        witness.setdefault("degree_"+str(degree), (seed, r+1, example))
        witness.setdefault("contributors_"+str(
            sum(val == deaths[0] for _seat, val in original)), seed)
        if (i+1) % 500 == 0:
            print("H137_PROGRESS", players, start, i+1, flush=True)
    assert counts["fatal"] + counts["no_public_death"] == n
    assert sum(v for k,v in counts.items() if k.startswith("minimal_changes_")) == counts["fatal"]
    assert sum(v for k,v in counts.items() if k.startswith("death_round_")) == counts["fatal"]
    assert sum(v for k,v in counts.items() if k.startswith("simultaneously_dead_rank_count_")) == counts["fatal"]
    print("H137_RESULT", players, start, n, dict(counts),
          "witnesses", witness, flush=True)
    return counts


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4,5,6))
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=30)
    a=p.parse_args()
    cohort(a.players, a.start, a.count, a.audit)
