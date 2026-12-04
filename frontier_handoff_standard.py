"""A narrowly gated nonowner target-to-frontier handoff for STANDARD FIVE/SIX.

Hypothesis: when a non-appointed seat would fall back to playing the target,
playing its adjacent future number sometimes completes a longer *simultaneous*
run by letting the appointed seat supply the target. Unlike target-last, this
only moves the target behind the next k values, and optionally only late.

No opponent's real unplayed cards are inspected. This is a SIMPLE opening
variant; do not attach old-opening-conditioned Bayesian endgames.

Development screen: FIVE 126500000 and SIX 126600000 (3500 seeds each).
Independent paired cohorts: FIVE 128500000 / 129500000, SIX
128600000 / 129600000 (20000 seeds each). No training on holdouts.
Mechanism diagnostic: FIVE 127500000, SIX 127600000 (8000 each).
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from evolved_codebook import BOOK, BookSix
from five_exact import five_champion
from final_round_reservation import independent_replay
from game import deal, play


@dataclass(frozen=True)
class FrontierHandoff:
    players: int
    reach: int = 2
    earliest_round: int = 2
    latest_round: int = 5

    def __post_init__(self):
        if self.players not in (5, 6) or not 1 <= self.reach <= 9:
            raise ValueError("requires FIVE/SIX and reach 1..9")
        if not 0 <= self.earliest_round <= self.latest_round <= 6:
            raise ValueError("invalid public round interval")

    def __call__(self, hand, target, history, player, rng):
        base = five_champion() if self.players == 5 else BookSix()
        ordinary = base(hand, target, history, player, rng)
        r = len(history)
        if ordinary != target or not self.earliest_round <= r <= self.latest_round:
            return ordinary
        owner = ((target - 1 + r) % 5 if self.players == 5
                 else BOOK[r][target - 1])
        if owner == player:
            return ordinary
        public = Counter(v for _, moves, _ in history for _, v in moves)
        if hand.count(target) + public[target] == 3:
            # Genuine private/public monopoly is already safe.
            return ordinary
        near = [v for v in set(hand) if target < v <= min(10, target + self.reach)]
        return min(near) if near else ordinary


def paired(new, old):
    n = len(old)
    if len(new) != n or n <= 1:
        raise ValueError("paired observations required")
    rescue = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regression = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    delta = (rescue - regression) / n
    variance = ((rescue + regression) / n - delta * delta) * n / (n - 1)
    return rescue, regression, 100 * delta, 196 * sqrt(max(variance, 0) / n)


def cohort(players, start, count, candidates=None, audit=20):
    base = five_champion() if players == 5 else BookSix()
    if candidates is None:
        candidates = {"late_two": FrontierHandoff(players)}
    policies = {"base": base, **candidates}
    results = {name: bytearray(count) for name in policies}
    first = {}
    for i in range(count):
        hands = deal(players, Random(start + i))
        for name, policy in policies.items():
            if i < audit:
                won, history = play(hands, policy, cards_per_turn=1, trace=True)
                assert (independent_replay(hands, history) > 10) == won
                assert all(len(moves) == players for _, moves, _ in history)
            else:
                won = play(hands, policy, cards_per_turn=1)
            results[name][i] = int(won)
        for name in candidates:
            if results[name][i] != results["base"][i]:
                first.setdefault((name, bool(results[name][i])), start + i)
    print("FRONTIER_HANDOFF", players, start, count, "base",
          sum(results["base"]), flush=True)
    for name in candidates:
        resc, reg, delta, half = paired(results[name], results["base"])
        print(name, "wins", sum(results[name]), "rescues", resc,
              "regressions", reg, "paired_gain_pp", round(delta, 5),
              "paired_95_half_pp", round(half, 5), "rescue_seed",
              first.get((name, True)), "regression_seed",
              first.get((name, False)), flush=True)
    return results


def screen(players, start, count=3500):
    candidates = {
        "k1": FrontierHandoff(players, 1, 0),
        "k2": FrontierHandoff(players, 2, 0),
        "k3": FrontierHandoff(players, 3, 0),
        "k5": FrontierHandoff(players, 5, 0),
        "k9": FrontierHandoff(players, 9, 0),
        "k2_early": FrontierHandoff(players, 2, 0, 1),
        "k2_late": FrontierHandoff(players, 2, 2),
    }
    return cohort(players, start, count, candidates)


def mechanism(players, start, count=8000):
    """Offline causal-pattern audit, NOT a legal policy information source.

    Compare just the FIRST round with divergent actions on each paired deal.
    Subsequent histories differ and must not be aligned as same information.
    """
    old = five_champion() if players == 5 else BookSix()
    new = FrontierHandoff(players)
    totals = Counter()
    witnesses = {}
    for seed in range(start, start + count):
        hands = deal(players, Random(seed))
        win0, hist0 = play(hands, old, trace=True)
        win1, hist1 = play(hands, new, trace=True)
        if hist0 == hist1:
            continue
        for r, (a, b) in enumerate(zip(hist0, hist1)):
            if a[:2] == b[:2]:
                continue
            assert a[0] == b[0]
            changed = sum(x != y for (_, x), (_, y) in zip(a[1], b[1]))
            progress = ("improve" if b[2] > a[2] else
                        "worse" if b[2] < a[2] else "equal")
            result = ("rescue" if win1 and not win0 else
                      "regression" if win0 and not win1 else
                      "same_win" if win0 else "same_loss")
            totals[(progress, result)] += 1
            totals[("changed_seats", changed)] += 1
            totals[("round", r)] += 1
            witnesses.setdefault((progress, result), seed)
            break
    print("FRONTIER_MECHANISM", players, start, count,
          dict(totals), "witnesses", witnesses, flush=True)
    return totals


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("screen", "confirm", "mechanism"))
    parser.add_argument("players", type=int, choices=(5, 6))
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int, nargs="?", default=None)
    args = parser.parse_args()
    if args.mode == "screen":
        screen(args.players, args.start, args.count or 3500)
    elif args.mode == "confirm":
        cohort(args.players, args.start, args.count or 20000)
    else:
        mechanism(args.players, args.start, args.count or 8000)
