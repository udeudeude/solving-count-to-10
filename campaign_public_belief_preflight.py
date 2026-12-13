"""Campaign killer: Can exact *common* public belief extend ONE round earlier?

SIX original STANDARD after TWO attributable rounds has six unknown
three-card hands. Count original *physical-card* compatible allocations
under the ACTUAL H196/H116 opening (not a uniform posterior that ignores
action selection). This is a tractability preflight for a public-belief
policy over third-round private-hand -> action prescriptions, NOT itself
a winning policy or an empirical strategy improvement.

There are no live player actions here; real residual hands are used ONLY
to check support against an independently simulated original game.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial, prod
from random import Random

from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from game import deal, play
from standard_champions import champion_standard, pre_h191_standard

SEEDS = tuple(20816160000 + i for i in range(6))
MAX_STATES = 20000


class StateCapReached(Exception):
    """Explicit computational cutoff, never an invalid physical theorem."""


def candidates(counts, size=3):
    """Distinct MULTISETS of actual available physical ranks."""
    return tuple(
        tri for tri in combinations_with_replacement(range(1, 11), size)
        if all(tri.count(rank) <= counts[rank - 1] for rank in set(tri))
    )


def exact_compatible_count(counts, options, shown=None, cap=MAX_STATES):
    """Exact ORIGINAL-initial-deal weighting, or explicit cap reached.

    For each seat the original unordered initial hand is its two publicly
    played ranks PLUS its hypothetical private three-card residual. Under
    an initially uniform physical deck, its integer multiplicity is
    initial_size! / product_r factorial(original_hand_count[r]).
    Crucially this is NOT the ordinary remaining-deck hypergeometric weight:
    treating the publicly selected earlier plays as random exposures would
    be a mathematically WRONG likelihood.
    """
    counts = tuple(counts)
    options = tuple(tuple(group) for group in options)
    if sum(counts) != 3 * len(options):
        raise ValueError("three residual cards per seat required")
    shown = tuple(Counter() for _ in options) if shown is None else tuple(
        Counter(v) for v in shown)
    if len(shown) != len(options):
        raise ValueError("played-card histories must match seats")
    weights = []
    for seat, possibilities in enumerate(options):
        sizes = 3 + sum(shown[seat].values())
        item = {}
        for tri in possibilities:
            original = shown[seat] + Counter(tri)
            denom = prod(factorial(k) for k in original.values())
            assert factorial(sizes) % denom == 0
            item[tri] = factorial(sizes) // denom
        weights.append(item)
    calls = [0]

    @lru_cache(maxsize=None)
    def dp(seat, remaining):
        calls[0] += 1
        if calls[0] > cap:
            raise StateCapReached
        if seat == len(options):
            return int(not any(remaining))
        total = 0
        for tri in options[seat]:
            ranks = Counter(tri)
            if any(remaining[v-1] < k for v, k in ranks.items()):
                continue
            nxt = list(remaining)
            for rank, k in ranks.items():
                nxt[rank-1] -= k
            total += weights[seat][tri] * dp(seat + 1, tuple(nxt))
        return total

    try:
        result = dp(0, counts)
    except StateCapReached:
        return None, calls[0], True
    return result, calls[0], False


def original_prefix(seed, turns=2):
    """Offline *independent* true-card audit, not a legal policy input."""
    physical = deal(6, Random(seed))
    assert tuple(map(len, physical)) == (5,) * 6
    assert Counter(v for h in physical for v in h) == Counter(
        {r: 3 for r in range(1, 11)}
    )
    won, history = play(
        physical, champion_standard(6), Random(seed+10000000), trace=True
    )
    assert (independent_replay(physical, history) > 10) == won
    if len(history) < turns:
        return None, None, won
    prefix = tuple(history[:turns])
    residual = [list(h) for h in physical]
    for before, moves, after in prefix:
        assert tuple(seat for seat, _ in moves) == tuple(range(6))
        for seat, rank in moves:
            residual[seat].remove(rank)
    assert all(len(h) == 3 for h in residual)
    return prefix, tuple(tuple(sorted(h)) for h in residual), won


def case(seed, cap=MAX_STATES):
    """A frozen physical-deal preflight, no champion policy alterations."""
    if seed not in SEEDS:
        raise ValueError("only six preregistered development seeds")
    prefix, actual, won = original_prefix(seed)
    if prefix is None:
        return dict(seed=seed, early_winner=True)
    used = Counter(rank for _before, moves, _after in prefix
                   for _seat, rank in moves)
    counts = tuple(3-used[v] for v in range(1, 11))
    assert sum(counts) == 18 and min(counts) >= 0
    assert Counter(rank for hand in actual for rank in hand) == Counter(
        {v: counts[v-1] for v in range(1, 11) if counts[v-1]}
    )
    opening = pre_h191_standard(6)
    available = candidates(counts)
    options = tuple(tuple(triple for triple in available
                          if prior_play_compatible(opening, triple, prefix, seat))
                    for seat in range(6))
    assert all(actual[seat] in options[seat] for seat in range(6)), (
        "actual physical private hand excluded from exact posterior", seed
    )
    shown = tuple(Counter(value for _before, moves, _after in prefix
                          for s, value in moves if s == seat)
                  for seat in range(6))
    total, states, cap_hit = exact_compatible_count(counts, options, shown, cap)
    if not cap_hit:
        assert total is not None and total > 0
    return dict(seed=seed, early_winner=False,
                observed_target=prefix[-1][2],
                types_per_seat=tuple(map(len, options)),
                states_seen=states,
                exact_physical_mass=total,
                capped=cap_hit,
                actual_private_hands_in_support=True)


def experiment():
    cases = [case(seed) for seed in SEEDS]
    result = dict(
        question="Can exact policy-conditioned SIX public belief scale to 3-card residual hands?",
        prespecified_seeds=SEEDS, max_states=MAX_STATES,
        original_30_card_six_player_five_round_game=True,
        player_actions_changed=False,
        complete_game_win_improvement_claimed=False,
        cases=cases,
        exact_completed=sum(not x.get("capped",False) for x in cases),
        cap_hits=sum(x.get("capped",False) for x in cases),
    )
    print("CAMPAIGN_PUBLIC_BELIEF_PREFLIGHT", json.dumps(result,sort_keys=True))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--all",action="store_true")
    args=parser.parse_args()
    if not args.all:
        parser.error("Use --all to run ONLY the preregistered six cases")
    experiment()
