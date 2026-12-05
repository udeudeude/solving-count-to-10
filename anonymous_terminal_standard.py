"""H106: exact anonymous exchangeable-model two-round outcome estimator.

Legal policy: own hand and public attributable history only. Opponent
current plays are an exchangeable hypergeometric sample, which is an
intentionally misspecified model of the actual champion-conditioned posterior.
No claim of actual expected-value or pointwise nonregression.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

CUT = {4: 6, 5: 4, 6: 3}
LAST_SLOTS = {4: 2, 5: 5, 6: 6}

def advance(target, counts):
    while target <= 10 and counts[target - 1] == 1:
        target += 1
    return target

def available_outcomes(pool, taken):
    """All anonymous physical draws with exact labeled-copy weights."""
    if len(pool) != 10 or min(pool) < 0 or taken < 0 or taken > sum(pool):
        raise ValueError("invalid physical pool or draw size")
    result = []
    chosen = [0] * 10
    def visit(i, need, weight):
        if i == 10:
            if need == 0:
                result.append((tuple(chosen), weight))
            return
        for k in range(min(pool[i], need) + 1):
            chosen[i] = k
            visit(i + 1, need - k, weight * comb(pool[i], k))
        chosen[i] = 0
    visit(0, taken, 1)
    assert sum(w for _, w in result) == comb(sum(pool), taken)
    return tuple(result)

@lru_cache(maxsize=25000)
def anonymous_scores(players, hand, target, history):
    """Return ((rank, expected-winning-labeled-worlds), ...), denominator.

    The current round is penultimate. At the final round every surviving card
    is compulsory, including FOUR's unequal 4+2 final-round capacities.
    Opponents' actual hands are never passed to this calculation.
    """
    if players not in CUT or len(history) != CUT[players] or not 1 <= target <= 10:
        raise ValueError("requires final-two-round STANDARD public prefix")
    if not 1 <= len(hand) <= 2 or any(not 1 <= v <= 10 for v in hand):
        raise ValueError("invalid private terminal hand")
    seen = Counter()
    expected_target = 1
    for round_index, (before, moves, after) in enumerate(history):
        expected = ((0, 1) if players == 4 and round_index >= 7
                    else tuple(range(players)))
        if tuple(p for p, _ in moves) != expected:
            raise ValueError("not one attributable active play per seat")
        if before != expected_target:
            raise ValueError("public progress target mismatch")
        round_counts = [0] * 10
        for _seat, value in moves:
            if not 1 <= value <= 10:
                raise ValueError("invalid card rank")
            round_counts[value - 1] += 1
        expected_target = advance(expected_target, round_counts)
        if after != expected_target:
            raise ValueError("public counting mismatch")
        seen.update(v for _, v in moves)
    if history[-1][2] != target:
        raise ValueError("history / target mismatch")
    remaining = tuple(3 - seen[v] for v in range(1, 11))
    if min(remaining) < 0 or sum(remaining) != players + LAST_SLOTS[players]:
        raise ValueError("not a physical residual deck")
    held = Counter(hand)
    external = tuple(remaining[i] - held[i + 1] for i in range(10))
    if min(external) < 0:
        raise ValueError("private hand contradicts physical residual deck")
    draws = available_outcomes(external, players - 1)
    norm = comb(sum(external), players - 1)
    scores = []
    for rank in sorted(set(hand)):
        total = 0
        for sample, weight in draws:
            first = list(sample)
            first[rank - 1] += 1
            after = advance(target, first)
            if after > 10:
                total += weight
            else:
                final = tuple(remaining[v] - first[v] for v in range(10))
                assert min(final) >= 0 and sum(final) == LAST_SLOTS[players]
                total += weight * int(advance(after, final) > 10)
        scores.append((rank, total))
    return tuple(scores), norm

@dataclass(frozen=True)
class AnonymousTerminal:
    players: int
    reference: object
    seat_mode: str = "all"  # all, zero, nominee
    threshold_percent: int = 0
    zero_only: bool = False

    def __post_init__(self):
        if (self.players not in CUT or self.seat_mode not in
                ("all", "zero", "nominee") or
                self.threshold_percent not in (0, 10, 25)):
            raise ValueError("invalid pre-agreed protocol")

    def __call__(self, hand, target, history, player, rng):
        original = self.reference(hand, target, history, player, rng)
        if original not in hand:
            raise AssertionError("champion returned an unavailable card")
        if len(history) != CUT[self.players] or len(set(hand)) != 2:
            return original
        if self.seat_mode == "zero" and player != 0:
            return original
        if self.seat_mode == "nominee" and player != (target - 1) % self.players:
            return original
        shown = Counter(v for _before, moves, _after in history for _, v in moves)
        if any(shown[v] == 3 for v in range(target, 11)):
            return original
        scores, denominator = anonymous_scores(self.players,
                        tuple(sorted(hand)), target, tuple(history))
        values = dict(scores)
        selected = min(values, key=lambda v: (-values[v], v))
        if (values[selected] <= values[original]
                or (values[selected] - values[original]) * 100 <
                   self.threshold_percent * denominator
                or (self.zero_only and values[original] != 0)):
            return original
        return selected

def cohort(players, start, count, audit=12):
    """Paired-seed source-engine comparisons; privacy respected in policy."""
    from game import deal, play
    from standard_champions import champion_standard
    from final_round_reservation import independent_replay
    from last_copy_shield_standard import paired
    if players not in CUT or count < 2:
        raise ValueError("primary one-card STANDARD only")
    reference = champion_standard(players)
    arms = {"champion": reference,
        "anonymous_all": AnonymousTerminal(players, reference),
        "anonymous_zero": AnonymousTerminal(players, reference, "zero"),
        "anonymous_nominee": AnonymousTerminal(players, reference, "nominee"),
        "anonymous_gate10": AnonymousTerminal(players, reference, "all", 10),
        "anonymous_zero_only": AnonymousTerminal(players, reference, "all", 0, True)}
    outcome = {name: bytearray(count) for name in arms}
    changes = Counter()
    witness = {}
    for k in range(count):
        seed = start + k
        hands = deal(players, Random(seed))
        traces = {}
        for name, policy in arms.items():
            won, transcript = play(hands, policy, Random(seed + 10_000_000),
                                   trace=True, cards_per_turn=1)
            outcome[name][k] = won
            traces[name] = transcript
            if k < audit:
                assert (independent_replay(hands, transcript) > 10) == won
                for round_index, (_t, moves, _after) in enumerate(transcript):
                    expected = tuple(p for p, h in enumerate(hands)
                                     if len(h) > round_index)
                    assert tuple(p for p, _v in moves) == expected
        for name in arms:
            if name == "champion":
                continue
            assert traces[name][:CUT[players]] == traces["champion"][:CUT[players]]
            if traces[name] != traces["champion"]:
                changes[name] += 1
                witness.setdefault((name, "changed"), seed)
            if outcome[name][k] and not outcome["champion"][k]:
                witness.setdefault((name, "rescue"), seed)
            if outcome["champion"][k] and not outcome[name][k]:
                witness.setdefault((name, "regression"), seed)
    print("H106_ANONYMOUS_TERMINAL", players, start, count,
          "wins", {name: sum(v) for name, v in outcome.items()},
          "changed_deals", dict(changes),
          "witnesses", {str(k): v for k, v in witness.items()}, flush=True)
    for name in arms:
        if name != "champion":
            r, l, d, h = paired(outcome[name], outcome["champion"])
            print("H106_PAIRED", players, start, count, name,
                  "rescues", r, "regressions", l,
                  "delta_pp", round(d, 6), "half95_pp", round(h, 6), flush=True)
    return outcome

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4, 5, 6))
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=12)
    options = parser.parse_args()
    cohort(options.players, options.start, options.count, options.audit)
