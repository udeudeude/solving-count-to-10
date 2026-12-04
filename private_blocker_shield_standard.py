"""Private Hall-blocker shield for FIVE/SIX one-card STANDARD.

A globally last-copy v is fatally spent if the same player's hand holds
ALL still-unrevealed copies of an earlier needed k in [target,v):
nobody else can supply k while that player reveals v. Thus v cannot
count now, and the now-exhausted v can never count later.

This extends the distant-capacity shield to NEAR future numbers and
uses only the acting seat's own cards and attributable public reveals.
It is pointwise no-regret against its chosen base, which is already the
no-regret advanced early shield with honest posterior-free fallback.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from advanced_early_shield_standard import AdvancedEarlyShield
from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import champion, paired


def monopoly_blockers(hand, target, normal, history):
    shown = Counter(v for _, moves, _ in history for _, v in moves)
    if normal < target or shown[normal] != 2:
        return ()
    if any(shown[v] == 3 for v in range(target, 11)):
        return ()
    own = Counter(hand)
    return tuple(k for k in sorted(own)
                 if target <= k < normal and own[k] == 3 - shown[k])


@dataclass(frozen=True)
class PrivateBlockerShield:
    base: object

    def __call__(self, hand, target, history, player, rng):
        normal = self.base(hand, target, history, player, rng)
        if normal not in hand:
            raise AssertionError("base selected absent card")
        blockers = monopoly_blockers(hand, target, normal, history)
        if not blockers:
            return normal
        # Spend the earliest private bottleneck first. The original
        # final-copy reveal was already mathematically fatal.
        return blockers[0]


def policies(players):
    if players not in (5, 6):
        raise ValueError("FIVE/SIX STANDARD only")
    ref = champion(players)
    early = AdvancedEarlyShield(players, ref, "obsolete")
    return {"champion": ref, "early": early,
            "private_blocker": PrivateBlockerShield(early)}


def cohort(players, start, count, audit=70):
    arms = policies(players)
    outcome = {name: bytearray(count) for name in arms}
    changes = Counter()
    first = {}
    for i in range(count):
        seed = start + i
        hands = deal(players, Random(seed))
        traces = {}
        for name, policy in arms.items():
            win, hist = play(hands, policy, Random(seed + 10_000_000),
                             trace=True, cards_per_turn=1)
            outcome[name][i] = win
            traces[name] = hist
            if i < audit:
                assert (independent_replay(hands, hist) > 10) == win
                for r, (_, moves, _) in enumerate(hist):
                    assert len(moves) == players
                    assert tuple(p for p, v in moves) == tuple(range(players))
                    for p, v in moves:
                        assert v in hands[p]
        # Exact theorem-level one-sided comparison, not a probability claim.
        assert not (outcome["champion"][i] and not outcome["early"][i]), (
            "earlier theorem false", players, seed)
        assert not (outcome["early"][i] and not outcome["private_blocker"][i]), (
            "private blocker theorem false", players, seed)
        ea, bb = traces["early"], traces["private_blocker"]
        if ea != bb:
            changes["private_blocker"] += 1
            j = next(j for j, (a, b) in enumerate(zip(ea, bb)) if a != b)
            assert ea[:j] == bb[:j]
            t, moves, _ = ea[j]
            new = dict(bb[j][1])
            remaining = [list(h) for h in hands]
            for _t, old_moves, _after in ea[:j]:
                for seat, val in old_moves:
                    remaining[seat].remove(val)
            changed = 0
            for seat, normal in moves:
                if new[seat] != normal:
                    changed += 1
                    blockers = monopoly_blockers(remaining[seat], t,
                                                normal, ea[:j])
                    assert blockers and blockers[0] == new[seat], (
                        players, seed, j, seat, normal, new[seat], blockers)
            assert changed
            first.setdefault("first_blocker", seed)
            assert not outcome["early"][i]
        if outcome["private_blocker"][i] != outcome["early"][i]:
            first.setdefault("blocker_rescue", seed)
        if outcome["private_blocker"][i] != outcome["champion"][i]:
            first.setdefault("champion_rescue", seed)
    print("PRIVATE_BLOCKER", players, start, count, "wins",
          {name: sum(v) for name, v in outcome.items()},
          "changed_deals", dict(changes), "first", first, flush=True)
    for reference in ("early", "champion"):
        r, l, d, h = paired(outcome["private_blocker"], outcome[reference])
        print("PRIVATE_BLOCKER_PAIRED", players, "vs", reference,
              "rescues", r, "regressions", l, "delta_pp", round(d, 6),
              "half95_pp", round(h, 6), flush=True)
    return outcome


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(5, 6))
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=70)
    x = p.parse_args()
    cohort(x.players, x.start, x.count, x.audit)
