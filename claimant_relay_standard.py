"""Public one-owner claimant relay: a skeptical FIVE/SIX STANDARD experiment.

Each active player must reveal exactly one card each round. A publicly
identified target claimant has absolute target priority. Other numbers retain
the established five-player cyclic or six-player BookSix ownership table.
The claimant can be reappointed after a public miss, but NEVER by consulting
another player's actual private hand.

Predeclared exploratory seeds: 117500000 / 117600000 (10,000 per count).
Prospective, disjoint confirmation seeds: 118500000 (20,000 FIVE);
118600000 and 119600000 (20,000 SIX each). Do not tune on confirmation.
The established computational champions use DIFFERENT openings; do not
reuse their exact Bayesian posteriors with this protocol.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from evolved_codebook import BOOK, BookSix
from five_exact import five_champion
from game import deal, play
from final_round_reservation import independent_replay


@dataclass(frozen=True)
class ClaimantRelay:
    players: int
    mode: str = "baton_absent"
    hop: int = 1
    nonowner_target_last: bool = False

    def __post_init__(self):
        if self.players not in (5, 6):
            raise ValueError("FIVE or SIX STANDARD only")
        if self.mode not in ("fixed", "skip", "baton_absent", "baton_stall"):
            raise ValueError("unsupported claimant mode")
        if self.hop not in (1, 2):
            raise ValueError("unsupported hop")

    def starting(self, target, round_number):
        if self.players == 6:
            return BOOK[round_number][target - 1]
        return (target - 1 + round_number) % self.players

    def nominate(self, target, round_number, absent, previous, earlier):
        """One public claimant, chosen without access to private hands."""
        nominee = self.starting(target, round_number)
        if (self.mode.startswith("baton") and earlier
                and earlier[-1][0] == target == earlier[-1][2]):
            if (self.mode == "baton_stall" or
                    (previous is not None and target in absent[previous])):
                nominee = (previous + self.hop) % self.players
        if self.mode in ("skip", "baton_absent", "baton_stall"):
            for offset in range(self.players):
                seat = (nominee + offset) % self.players
                if target not in absent[seat]:
                    return seat
        return nominee

    def state(self, history):
        """Proven absences and last nominee reconstructed only from history.

        The designated seat ALWAYS plays the target if held. Consequently,
        a different observed play proves its current target absent. Because
        cards are never acquired, that absence remains true later.
        """
        absent = [set() for _ in range(self.players)]
        previous = None
        for r, (target, moves, _after) in enumerate(history):
            nominee = self.nominate(target, r, absent, previous, history[:r])
            observed = dict(moves)
            if nominee not in observed:
                raise AssertionError("designated claimant inactive")
            if observed[nominee] != target:
                absent[nominee].add(target)
            previous = nominee
        return absent, previous

    def __call__(self, hand, target, history, player, rng):
        if not hand or not 0 <= player < self.players:
            raise ValueError("active player and valid seat required")
        r = len(history)
        if r >= (30 + self.players - 1) // self.players:
            raise ValueError("no STANDARD round available")
        values = sorted(set(hand))
        absent, previous = self.state(history)
        nominee = self.nominate(target, r, absent, previous, history)
        if player == nominee and target in hand:
            return target

        discarded = Counter(v for _, moves, _ in history for _, v in moves)
        certified = [v for v in values if target <= v < target + 3
                     and hand.count(v) + discarded[v] == 3]
        if certified:
            return certified[0]

        def owner(v):
            return nominee if v == target else self.starting(v, r)

        unowned_future = [v for v in values if v >= target
                          and owner(v) != player]
        if self.nonowner_target_last:
            # A nonnominee's ordinary fallback should not play the target
            # while another unowned future card is available. It must still
            # play SOMETHING, and a privately certified target still wins.
            unowned_future = ([v for v in unowned_future if v != target]
                              + [v for v in unowned_future if v == target])
        groups = (
            [v for v in values if v >= target and owner(v) == player],
            [v for v in values if v < target and owner(v) == player],
            [v for v in values if v < target and owner(v) != player],
            unowned_future,
        )
        return next(v for group in groups for v in group)


def candidates(players):
    base = five_champion() if players == 5 else BookSix()
    return {
        "base": base,
        "target_first": ClaimantRelay(players, "fixed"),
        "skip": ClaimantRelay(players, "skip"),
        "baton_absent_1": ClaimantRelay(players, "baton_absent", 1),
        "baton_absent_2": ClaimantRelay(players, "baton_absent", 2),
        "baton_stall_1": ClaimantRelay(players, "baton_stall", 1),
        "baton_stall_2": ClaimantRelay(players, "baton_stall", 2),
    }


def paired(new, old):
    n = len(old)
    if n != len(new) or n < 2:
        raise ValueError("paired sample size")
    rescued = sum(bool(a) and not bool(b) for a, b in zip(new, old))
    regressed = sum(bool(b) and not bool(a) for a, b in zip(new, old))
    delta = (rescued - regressed) / n
    variance = ((rescued + regressed) / n - delta * delta) * n / (n - 1)
    return rescued, regressed, 100 * delta, 196 * sqrt(max(variance, 0) / n)


def cohort(players, start, count, shortlist=False, audit=30):
    chosen = candidates(players)
    if shortlist:
        chosen = {k: chosen[k] for k in (
            "base", "target_first", "baton_absent_1", "baton_absent_2")}
    out = {name: bytearray(count) for name in chosen}
    first = {}
    for i in range(count):
        hands = deal(players, Random(start+i))
        for name, policy in chosen.items():
            if i < audit:
                won, history = play(hands, policy, trace=True, cards_per_turn=1)
                assert (independent_replay(hands, history) > 10) == won
                assert all(len(moves) == players for _, moves, _ in history)
            else:
                won = play(hands, policy, cards_per_turn=1)
            out[name][i] = int(won)
        for name in chosen:
            if name != "base" and out[name][i] != out["base"][i]:
                first.setdefault((name, bool(out[name][i])), start+i)
    print("CLAIMANT_RELAY", players, start, count, "base",
          sum(out["base"]), flush=True)
    for name, values in out.items():
        if name == "base":
            continue
        rescue, reg, gain, half = paired(values, out["base"])
        print(name, "wins", sum(values), "rescue", rescue,
              "regress", reg, "gain_pp", round(gain, 5),
              "95_half_pp", round(half, 5),
              "first_rescue", first.get((name, True)),
              "first_regression", first.get((name, False)), flush=True)
    return out


if __name__ == "__main__":
    import argparse
    arg = argparse.ArgumentParser()
    arg.add_argument("players", type=int, choices=(5, 6))
    arg.add_argument("start", type=int)
    arg.add_argument("count", type=int)
    arg.add_argument("--shortlist", action="store_true")
    args = arg.parse_args()
    cohort(args.players, args.start, args.count,
           shortlist=args.shortlist)
