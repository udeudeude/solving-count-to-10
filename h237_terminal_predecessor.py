"""H237: real-win last-two-round predecessor synchronization for FOUR/FIVE/SIX.

Every candidate calls its original count-specific champion first, then may
replace that one card at the penultimate decision. All *previous* public
opening decisions and hence champion original-deal posteriors are untouched.
No actual opponent hand enters a live decision. Last round is compulsory.
This is NOT the H236 retrospective three-round omniscient policy.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from standard_champions import champion_standard

CUT = {4: 6, 5: 4, 6: 3}
SIZES = {4: (8, 8, 7, 7), 5: (6,) * 5, 6: (5,) * 6}
MODES = ("last_target", "scarce_successor", "leased_successor")
SEEDS = {
    4: (1691400000, 1692400000),
    5: (1691500000, 1692500000),
    6: (1691600000, 1692600000),
}
COUNT = {4: 300, 5: 300, 6: 200}


def synchronized_choice(players, mode, hand, target, history, seat, normal):
    """Public-and-own-hand-only penultimate decision, deterministic and legal."""
    if players not in CUT or mode not in MODES:
        raise ValueError("H237 4/5/6 one-card registered modes only")
    if normal not in hand:
        raise ValueError("reference attempted unowned card")
    if (len(history) != CUT[players] or len(hand) != 2 or
            len(set(hand)) != 2 or target not in hand or normal == target):
        return normal
    shown = Counter(v for _before, moves, _after in history
                    for _player, v in moves)
    if mode == "last_target":
        claim = shown[target] == 2
    else:
        claim = target < 10 and shown[target + 1] == 2
        if mode == "leased_successor":
            claim = claim and seat == (target - 1 + len(history)) % players
    return target if claim else normal


@dataclass(frozen=True)
class H237Predecessor:
    players: int
    mode: str
    base: object

    def __post_init__(self):
        if self.players not in CUT or self.mode not in MODES:
            raise ValueError("only registered H237 one-card models")

    def __call__(self, hand, target, history, seat, rng):
        # Critically: the champion is called with exactly its actual own hand,
        # attributed public history and public player ID. No other private state.
        usual = self.base(hand, target, history, seat, rng)
        return synchronized_choice(self.players, self.mode, hand,
                                   target, history, seat, usual)


def exact_paired_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.0
    tail = sum(comb(n, k) for k in range(min(rescues, regressions) + 1))
    return min(1.0, 2 * tail / 2**n)


def cohort(players, start, count=None, audit=10):
    if players not in COUNT or start not in SEEDS[players]:
        raise ValueError("unregistered STANDARD cohort")
    count = COUNT[players] if count is None else count
    if not 2 <= count <= COUNT[players] or not 0 <= audit <= count:
        raise ValueError("invalid registered H237 cohort size or audit")
    incumbent = champion_standard(players)
    policies = {"champion": incumbent}
    policies.update({mode: H237Predecessor(players, mode, incumbent)
                     for mode in MODES})
    wins = {name: bytearray(count) for name in policies}
    diagnostics = Counter()
    witnesses = {}
    for k in range(count):
        seed = start + k
        physical = deal(players, Random(seed))
        if tuple(map(len, physical)) != SIZES[players]:
            raise AssertionError("wrong original 30-card STANDARD deal shape")
        histories = {}
        for name, policy in policies.items():
            won, history = play(physical, policy, Random(seed + 10000000),
                                trace=True, cards_per_turn=1)
            wins[name][k] = int(won)
            histories[name] = history
            if k < audit:
                if (independent_replay(physical, history) > 10) != won:
                    raise AssertionError(("independent replay", players, seed, name))
            for r, (_before, moves, _after) in enumerate(history):
                expected = tuple(s for s, size in enumerate(SIZES[players])
                                 if size > r)
                if tuple(s for s, _v in moves) != expected:
                    raise AssertionError(("active seats", players, seed, name, r))
        control = histories["champion"]
        for mode in MODES:
            changed = histories[mode] != control
            if histories[mode][:CUT[players]] != control[:CUT[players]]:
                raise AssertionError(("altered original-physical public opening",
                                      players, seed, mode))
            if changed:
                diagnostics[(mode, "changed_history")] += 1
                witnesses.setdefault((mode, "changed"), seed)
                if len(control) <= CUT[players] or len(histories[mode]) <= CUT[players]:
                    raise AssertionError(("an early trajectory changed", seed, mode))
                c = dict(control[CUT[players]][1])
                a = dict(histories[mode][CUT[players]][1])
                changed_seats = [s for s in c if c[s] != a[s]]
                if not changed_seats:
                    raise AssertionError(("changed outcome without changed action",
                                          seed, mode))
                diagnostics[(mode, "changed_actions")] += len(changed_seats)
                # Independent audit at *every* actual-changing history.
                if (independent_replay(physical, histories[mode]) > 10) != bool(wins[mode][k]):
                    raise AssertionError(("candidate divergence replay", seed, mode))
                if (independent_replay(physical, control) > 10) != bool(wins["champion"][k]):
                    raise AssertionError(("reference divergence replay", seed, mode))
            if wins[mode][k] and not wins["champion"][k]:
                witnesses.setdefault((mode, "rescue"), seed)
                diagnostics[(mode, "rescue")] += 1
            if wins["champion"][k] and not wins[mode][k]:
                witnesses.setdefault((mode, "regression"), seed)
                diagnostics[(mode, "regression")] += 1
        if (k + 1) % 100 == 0:
            print("H237_PROGRESS", players, start, k+1, "wins",
                  {m: sum(x) for m, x in wins.items()}, flush=True)
    print("H237_COMPLETE", players, start, count,
          "actual_wins", {m: sum(x) for m, x in wins.items()},
          "diagnostics", {str(k): v for k, v in sorted(diagnostics.items())},
          "witnesses", {str(k): v for k, v in witnesses.items()}, flush=True)
    for mode in MODES:
        r = diagnostics[(mode, "rescue")]
        l = diagnostics[(mode, "regression")]
        print("H237_PAIRED", players, start, mode,
              "rescues", r, "regressions", l,
              "delta_pp", round(100 * (r-l) / count, 6),
              "p_exact", exact_paired_p(r,l), flush=True)
    return wins


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4, 5, 6))
    p.add_argument("start", type=int)
    p.add_argument("count", nargs="?", type=int)
    x = p.parse_args()
    cohort(x.players, x.start, x.count)
