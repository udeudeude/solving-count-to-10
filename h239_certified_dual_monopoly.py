"""H239: pointwise-safe target/dual-last-copy temporal inversion, 4/5/6 STANDARD.

The second alternative to H238's obsolete target exchange: if the actor
alone holds the final physical copies of both the current target and the
future rank the champion wants to discard, that future rank's discard
makes an incumbent victory impossible. Play the target now instead.

All decisions before the penultimate round are exactly champion decisions.
No actor reads other unplayed hands; the public trace contains attributed cards.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h237_terminal_predecessor import CUT, SIZES
from h238_certified_obsolete_target import H238CertifiedExchange
from standard_champions import champion_standard

STARTS = {
    4: (1711400000, 1712400000),
    5: (1711500000, 1712500000),
    6: (1711600000, 1712600000),
}
COUNT = {4: 350, 5: 350, 6: 250}


def certified_choice(players, hand, target, history, seat, usual):
    """Local, attributable-public-only, pointwise non-regressing decision.

    The seat argument is deliberately unused: certification does not need
    a fixed seat assignment. It remains part of the policy's normal interface.
    """
    if players not in CUT:
        raise ValueError("H239 applies only to 4/5/6 STANDARD")
    if usual not in hand:
        raise ValueError("baseline attempted to play an unowned card")
    if (len(history) != CUT[players] or len(hand) != 2 or
            len(set(hand)) != 2 or target not in hand or usual == target):
        return usual
    shown = Counter(v for _before, moves, _after in history
                    for _player, v in moves)
    if shown[target] != 2:
        return usual
    # H238's established safe branch: replacing an obsolete discard.
    if usual < target:
        return target
    # H239's new branch: otherwise the usual play destroys the last
    # surviving copy of a needed higher rank while the current target
    # cannot be counted this round.
    if usual > target and shown[usual] == 2:
        return target
    return usual


@dataclass(frozen=True)
class H239CertifiedDualMonopoly:
    players: int
    base: object

    def __post_init__(self):
        if self.players not in CUT:
            raise ValueError("4/5/6 one-card STANDARD only")

    def __call__(self, hand, target, history, seat, rng):
        usual = self.base(hand, target, history, seat, rng)
        return certified_choice(self.players, hand, target,
                                history, seat, usual)


def exact_paired_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.0
    return min(1.0, 2 * sum(comb(n, k) for k in
                           range(min(rescues, regressions) + 1)) / (2 ** n))


def cohort(players, start, count=None, audit=10):
    """Prospectively frozen actual game victories; not physical oracle scores."""
    if players not in COUNT or start not in STARTS[players]:
        raise ValueError("unknown H239 STANDARD cohort")
    count = COUNT[players] if count is None else count
    if not 2 <= count <= COUNT[players] or not 0 <= audit <= count:
        raise ValueError("invalid H239 count or audit")
    base = champion_standard(players)
    policies = {
        "champion": base,
        "h238_obsolete": H238CertifiedExchange(players, base),
        "h239_dual": H239CertifiedDualMonopoly(players, base),
    }
    wins = {name: bytearray(count) for name in policies}
    changes = Counter()
    first = {}
    for k in range(count):
        seed = start + k
        hands = deal(players, Random(seed))
        if tuple(map(len, hands)) != SIZES[players]:
            raise AssertionError(("wrong 30-card original hand shape", players, seed))
        traces = {}
        for name, policy in policies.items():
            won, trace = play(hands, policy, Random(seed + 10000000),
                              cards_per_turn=1, trace=True)
            wins[name][k] = int(won)
            traces[name] = trace
            if k < audit or (name != "champion" and
                             trace != traces["champion"]):
                if (independent_replay(hands, trace) > 10) != won:
                    raise AssertionError(("independent replay mismatch", seed, name))
            for r, (_before, cards, _after) in enumerate(trace):
                active = tuple(s for s, size in enumerate(SIZES[players]) if size > r)
                if tuple(s for s, _v in cards) != active:
                    raise AssertionError(("unattributed or illegal active seat", seed, r))
        c, obsolete, dual = (wins[name][k] for name in policies)
        if c > obsolete or obsolete > dual:
            raise AssertionError(("pointwise certified dominance failure", seed,
                                  c, obsolete, dual))
        for name in ("h238_obsolete", "h239_dual"):
            trace = traces[name]
            reference = traces["champion"]
            if trace[:CUT[players]] != reference[:CUT[players]]:
                raise AssertionError(("modified historical Bayesian posterior", seed))
            if trace == reference:
                continue
            changes[(name, "changed_games")] += 1
            first.setdefault((name, "first_changed"), seed)
            if len(trace) <= CUT[players] or len(reference) <= CUT[players]:
                raise AssertionError(("unexpected early termination", seed))
            before, original_moves, _after = reference[CUT[players]]
            newer_before, altered_moves, _after_new = trace[CUT[players]]
            if before != newer_before:
                raise AssertionError(("prefix target differs", seed))
            left, right = dict(original_moves), dict(altered_moves)
            altered = [s for s in left if left[s] != right[s]]
            if len(altered) != 1:
                raise AssertionError(("multiple penultimate seats changed", seed, altered))
            actor = altered[0]
            remaining = list(hands[actor])
            for _t, cards, _a in reference[:CUT[players]]:
                for p, v in cards:
                    if p == actor:
                        remaining.remove(v)
            shown = Counter(v for _t, cards, _a in reference[:CUT[players]]
                            for _p, v in cards)
            u = left[actor]
            if (len(remaining) != 2 or set(remaining) != {before, u}
                    or shown[before] != 2 or right[actor] != before or
                    not (u < before or (u > before and shown[u] == 2))):
                raise AssertionError(("invalid exact public certificate", seed,
                                      actor, before, u, remaining))
            changes[(name, "obsolete" if u < before else "future_last")] += 1
            if name == "h239_dual" and u > before:
                first.setdefault(("h239_dual", "first_future_last"), seed)
        if dual > c:
            first.setdefault(("h239_dual", "first_actual_rescue"), seed)
        if obsolete > c:
            first.setdefault(("h238_obsolete", "first_actual_rescue"), seed)
        if dual > obsolete:
            first.setdefault(("h239_dual", "first_incremental_rescue"), seed)
        if (k + 1) % 100 == 0:
            print("H239_PROGRESS", players, start, k + 1,
                  {m: sum(x) for m, x in wins.items()}, flush=True)
    totals = {m: sum(x) for m, x in wins.items()}
    r_old = sum(int(b > a) for a, b in zip(
        wins["champion"], wins["h238_obsolete"]))
    r_new = sum(int(b > a) for a, b in zip(
        wins["h238_obsolete"], wins["h239_dual"]))
    print("H239_COMPLETE", players, start, count, "actual_wins", totals,
          "h238_rescues", r_old, "incremental_h239_rescues", r_new,
          "h239_total_rescues", r_old + r_new,
          "p_vs_champion", exact_paired_p(r_old + r_new, 0),
          "changes", dict(changes), "first", {str(k): v for k, v in first.items()},
          flush=True)
    return wins


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int, choices=(4, 5, 6))
    parser.add_argument("start", type=int)
    parser.add_argument("count", nargs="?", type=int)
    args = parser.parse_args()
    cohort(args.players, args.start, args.count)
