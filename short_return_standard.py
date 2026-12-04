"""Selective short-return ownership clocks for FOUR/FIVE/SIX STANDARD.

Experimental, legal distributed protocols. Public ranking certificates are
inferred only from attributable preceding actions. The clock may revisit an
owner early, making otherwise dormant information actionable, but this need
not improve terminal success: lost time diversity can be costly.

No information about an opponent's unplayed cards enters a policy.
"""
from dataclasses import dataclass
from random import Random

from game import deal, play
from reverse_clock import MovingClock
from rank_absence_standard import RankedAbsenceClock, RankedPluralityRescue, paired
from final_round_reservation import independent_replay

PHASES = {
    "reverse": (0, -1, -2, -3, -4, -5, -6, -7),
    "echo02": (0, -1, 0, -2, -1, -3, -2, -4),
    "echo03": (0, -1, -2, 0, -3, -1, -4, -2),
    "bounce": (0, -1, -2, -1, 0, -1, -2, -1),
}


@dataclass(frozen=True)
class ShortReturnClock(RankedAbsenceClock):
    pattern: str = "echo02"
    window: int = 0  # -1 means all currently uncounted numbers
    ranked: bool = True

    def __post_init__(self):
        super().__post_init__()
        if self.pattern not in PHASES or self.window < -1 or self.window > 9:
            raise ValueError("invalid short-return configuration")

    def owner(self, value, target, round_number, absent):
        echo = self.window == -1 or value <= target + self.window
        offset = (PHASES[self.pattern][round_number]
                  if echo else self.step * round_number)
        first = (value - 1 + offset) % self.players
        if self.reroute == "none" or (
                self.reroute == "target" and value != target):
            return first
        for shift in range(self.players):
            candidate = (first + shift) % self.players
            if value not in absent[candidate]:
                return candidate
        return first

    def public_absences(self, history):
        if self.ranked:
            return RankedAbsenceClock.public_absences(self, history)
        return MovingClock.public_absences(self, history)


@dataclass(frozen=True)
class ScarcityClaimClock(RankedAbsenceClock):
    """Wild negative control: let each holder independently claim target.

    The rule is individually plausible but can cause synchronized collisions.
    Its inferred target-absence counts are genuine public evidence, not a
    statement that there is only one remaining target copy.
    """
    min_absent_others: int = 1
    earliest_round: int = 1

    def __post_init__(self):
        super().__post_init__()
        if not 1 <= self.min_absent_others < self.players:
            raise ValueError("invalid absence threshold")

    def __call__(self, hand, target, history, player, rng):
        if target in hand and len(history) >= self.earliest_round:
            missing = self.public_absences(history)
            known = sum(target in missing[q]
                        for q in range(self.players) if q != player)
            if known >= self.min_absent_others:
                return target
        return super().__call__(hand, target, history, player, rng)


def policy(players, kind):
    if kind == "baseline":
        return (RankedPluralityRescue() if players == 4 else
                MovingClock(players, step=-1, horizon=1, reroute="all"))
    if kind.startswith("echo"):
        p, window, ranked = kind.split(":")
        clock = ShortReturnClock(players, step=-1, horizon=1,
                                 reroute="all", pattern=p,
                                 window=int(window),
                                 ranked=bool(int(ranked)))
        return RankedPluralityRescue(baseline=clock) if players == 4 else clock
    if kind.startswith("scarcity"):
        _, threshold, start = kind.split(":")
        clock = ScarcityClaimClock(players, step=-1, horizon=1,
                                   reroute="all",
                                   min_absent_others=int(threshold),
                                   earliest_round=int(start))
        return RankedPluralityRescue(baseline=clock) if players == 4 else clock
    raise ValueError(kind)


def cohort(players, start, n, audit=25):
    if players not in (4, 5, 6):
        raise ValueError("FOUR/FIVE/SIX only")
    kinds = ("baseline", "echo02:0:0", "echo02:0:1",
             "echo03:0:0", "echo03:0:1", "echo03:-1:1",
             "scarcity:1:2", "scarcity:2:2")
    plans = {k: policy(players, k) for k in kinds}
    out = {k: bytearray(n) for k in kinds}
    earliest = {}
    extra_absences = 0
    for i in range(n):
        seed = start + i
        hands = deal(players, Random(seed))
        for name, plan in plans.items():
            if i < audit:
                win, transcript = play(hands, plan, Random(seed+10_000_000),
                                        cards_per_turn=1, trace=True)
                assert (independent_replay(hands, transcript) > 10) == win
                for r, (_before, moves, _after) in enumerate(transcript):
                    assert tuple(p for p, _ in moves) == tuple(
                        p for p, h in enumerate(hands) if len(h) > r)
                # The independent auditor may inspect real hands, never plans.
                clock = plan.baseline if players == 4 else plan
                if clock.__class__ in (ShortReturnClock, ScarcityClaimClock):
                    remaining = [list(h) for h in hands]
                    for r, (_before, moves, _after) in enumerate(transcript):
                        for p, v in moves:
                            remaining[p].remove(v)
                        inferred = clock.public_absences(transcript[:r+1])
                        for p in range(players):
                            assert not set(remaining[p]) & inferred[p], (
                                players, name, seed, r, p, remaining[p],
                                inferred[p])
            else:
                win = play(hands, plan, Random(seed+10_000_000),
                           cards_per_turn=1)
            out[name][i] = win
            if win != out["baseline"][i] and name != "baseline":
                earliest.setdefault((name, "rescue" if win else "regression"),
                                    seed)
    for name in kinds:
        wins = sum(out[name])
        r, l, gain, half = paired(out[name], out["baseline"])
        print("SHORT_RETURN", players, start, n, name,
              "wins", wins, "reference", sum(out["baseline"]),
              "rescue", r, "regress", l, "gain_pp", gain,
              "95_half_pp", half, flush=True)
    # Pre-specified direct ablations: identical ownership schedule and
    # card deals, only ranked versus obsolete-only inference changes.
    for plain, ranked in (("echo02:0:0", "echo02:0:1"),
                          ("echo03:0:0", "echo03:0:1")):
        saved, lost, diff, interval = paired(out[ranked], out[plain])
        print("RANKED_ECHO_ABLATION", players, start, n,
              "plain", plain, "ranked", ranked,
              "wins", sum(out[plain]), sum(out[ranked]),
              "rescue", saved, "regress", lost,
              "gain_pp", diff, "95_half_pp", interval, flush=True)
    print("SHORT_RETURN_WITNESSES", players, earliest, flush=True)
    return out


if __name__ == "__main__":
    import sys
    cohort(int(sys.argv[1]) if len(sys.argv) > 1 else 5,
           int(sys.argv[2]) if len(sys.argv) > 2 else 349500000,
           int(sys.argv[3]) if len(sys.argv) > 3 else 500,
           int(sys.argv[4]) if len(sys.argv) > 4 else 25)
