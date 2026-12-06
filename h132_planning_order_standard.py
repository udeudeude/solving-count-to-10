"""H132: Extra Bayesian sweeps and imaginary planning-order reversal.

Play remains simultaneous. The 'order' is solely the common offline
coordinate-ascent order of contingent seat prescriptions, computable from
attributable public history. Each acting seat reads only its own cards.
Development cohorts are disjoint from all preceding holdouts.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from anonymous_terminal_standard import CUT
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h124_correct_five import CorrectedChampionFive, corrected_public_team_five
from h128_four_true_prior import CorrectedFourTeam, plan
from last_copy_shield_standard import paired
from standard_champions import pre_h154_four, pre_h126_six, pre_h141_five, pre_h160_standard


@dataclass(frozen=True)
class ReorderedTeamSix:
    """SIX-specific common 3-pass coordinator; no changed public opening."""
    passes: int = 3
    order: str = "best"

    def __post_init__(self):
        if self.passes not in (2, 3) or self.order not in ("forward", "reverse", "best"):
            raise ValueError("unsupported SIX common planning configuration")

    def __call__(self, hand, target, history, player, rng):
        old = pre_h126_six()(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2:
            return old
        tables, mass, _stats = exact_public_team_plan_six(
            tuple(history), 10000, self.passes, self.order, "h116", "initial")
        if not tables:
            return old
        pair = tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("real private pair omitted", player, pair))
        move = tables[player][pair]
        if move not in hand:
            raise AssertionError("chosen card missing from private hand")
        return move


def alternative(players):
    if players == 4:
        return CorrectedFourTeam(3, "initial")
    if players == 5:
        return CorrectedChampionFive(3)
    if players == 6:
        return ReorderedTeamSix(3, "best")
    raise ValueError("FOUR/FIVE/SIX STANDARD only")


def conditional_comparison(players, prefix):
    """(old expected victory mass, new mass, world mass, changed prescriptions).

    Results are conditioned on the same original physical deal and identical
    public opening. They prove expected *conditional* improvement, not
    superiority on each dealt game or any early-exhausted branch.
    """
    prefix = tuple(prefix)
    if len(prefix) != CUT[players]:
        raise ValueError("requires public two-round cutoff")
    if players == 4:
        t2, a = plan(prefix, 2, "initial")
        t3, b = plan(prefix, 3, "initial")
        old, new, mass = a[1], b[1], a[2]
        assert b[2] == mass
        changes = int(t2 != t3)
    elif players == 5:
        t2, m2, a = corrected_public_team_five(prefix, 2)
        t3, m3, b = corrected_public_team_five(prefix, 3)
        old, new, mass = a[1], b[1], m2
        assert m2 == m3
        changes = int(t2 != t3)
    elif players == 6:
        t2, m2, a = exact_public_team_plan_six(
            prefix, 10000, 2, "forward", "h116", "initial")
        t3, m3, b = exact_public_team_plan_six(
            prefix, 10000, 3, "best", "h116", "initial")
        old, new, mass = a[2], b[2], m2
        assert m2 == m3
        changes = int(t2 != t3)
    else:
        raise ValueError("FOUR/FIVE/SIX only")
    if mass:
        assert 0 <= old <= new <= mass, (players, prefix, old, new, mass)
    else:
        assert not old and not new
    return old, new, mass, changes


def cohort(players, start, count, audit=15):
    if players not in (4, 5, 6) or count < 2:
        raise ValueError("requires 4/5/6 STANDARD and >=2 deals")
    # FIVE in H132 compared historical H127, not the later promoted H141.
    # Keep the historical experimental control frozen after champion promotion.
    champ = (pre_h154_four() if players == 4 else
             pre_h141_five() if players == 5 else pre_h160_standard(6))
    challenger = alternative(players)
    outcomes = {"champion": bytearray(count), "extra_sweep": bytearray(count)}
    stats = Counter()
    first = {}
    conditional = []
    for i in range(count):
        seed = start + i
        hands = deal(players, Random(seed))
        a, ta = play(hands, champ, Random(seed + 10000000),
                     trace=True, cards_per_turn=1)
        b, tb = play(hands, challenger, Random(seed + 10000000),
                     trace=True, cards_per_turn=1)
        outcomes["champion"][i] = a
        outcomes["extra_sweep"][i] = b
        assert ta[:CUT[players]] == tb[:CUT[players]], (players, seed)
        if i < audit or ta != tb:
            for victory, transcript in ((a, ta), (b, tb)):
                assert (independent_replay(hands, transcript) > 10) == victory
                assert all(tuple(p for p, _v in moves) == tuple(
                    p for p, hand in enumerate(hands) if len(hand) > round_index)
                    for round_index, (_t, moves, _after) in enumerate(transcript))
        if a and not b:
            first.setdefault("regression", seed)
        if b and not a:
            first.setdefault("rescue", seed)
        if ta != tb:
            stats["changed_games"] += 1
        if len(ta) > CUT[players]:
            old, new, mass, changes = conditional_comparison(
                players, ta[:CUT[players]])
            stats["eligible_prefixes"] += int(bool(mass))
            stats["strict_expected_gains"] += int(new > old)
            stats["changed_tables"] += changes
            if mass:
                conditional.append((new - old) / mass)
                if new > old:
                    first.setdefault("positive_public_expected_gain", seed)
            else:
                conditional.append(0.0)
        else:
            conditional.append(0.0)
        if (i + 1) % 100 == 0:
            print("H132_PROGRESS", players, start, i + 1,
                  {k: sum(v) for k, v in outcomes.items()}, flush=True)
    mean = sum(conditional) / count
    var = sum((x - mean) ** 2 for x in conditional) / (count - 1)
    r, l, delta, half = paired(outcomes["extra_sweep"], outcomes["champion"])
    print("H132_RESULT", players, start, count,
          "wins", {k: sum(v) for k, v in outcomes.items()},
          "rescues", r, "regressions", l,
          "delta_pp", round(delta, 6), "half95_pp", round(half, 6),
          "exact_expected_delta_pp", round(100 * mean, 6),
          "expected_half95_pp", round(100 * 1.96 * sqrt(var / count), 6),
          "stats", dict(stats), "witnesses", first, flush=True)
    return outcomes


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4, 5, 6))
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=15)
    args = parser.parse_args()
    cohort(args.players, args.start, args.count, args.audit)
