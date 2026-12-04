"""No-regret early distant-last-copy protection for FIVE/SIX advanced STANDARD.

This does NOT pretend that the Bayesian posterior survives an altered opening:
if its exact historical likelihood becomes impossible, the next move uses a
preagreed own-hand/public-history fallback. Both before and after a shield,
the playable protocol sees no hidden opponent cards.

First-divergence theorem: the baseline must have selected a final physical
copy v >= target + active players; that card cannot count now, so the baseline
necessarily loses. Any later legal behavior is therefore non-regressive.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import champion, paired


def fallback_choice(hand, target, history, player, rng):
    """A deliberately posterior-free, legal one-card continuation."""
    good = sorted(v for v in set(hand) if v >= target)
    return good[0] if good else min(hand)


@dataclass(frozen=True)
class AdvancedEarlyShield:
    players: int
    base: object
    ordering: str = "safe"

    def __post_init__(self):
        if self.players not in (5, 6):
            raise ValueError("advanced five/six only")
        if self.ordering not in ("safe", "obsolete", "highest"):
            raise ValueError(self.ordering)

    def __call__(self, hand, target, history, player, rng):
        try:
            normal = self.base(hand, target, history, player, rng)
        except (AssertionError, ValueError):
            # A deliberate preagreed response to an impossible original
            # opening likelihood. We NEVER use an invented Bayesian posterior.
            normal = fallback_choice(hand, target, history, player, rng)
        if normal not in hand:
            raise AssertionError("base/fallback returned a card outside own hand")
        alternatives = sorted(set(hand) - {normal})
        if not alternatives:
            return normal
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        active = self.players  # All five/six seats retain cards each round.
        if (shown[normal] != 2 or normal < target + active or
                any(shown[v] == 3 for v in range(target, 11))):
            return normal
        if self.ordering == "safe":
            return min(alternatives, key=lambda v: (
                shown[v] == 2 and v >= target + active,
                v < target, abs(v-target), v))
        if self.ordering == "obsolete":
            return min(alternatives, key=lambda v: (
                v >= target, shown[v] == 2, v))
        return max(alternatives)


def cohort(players, start, n, audit=16):
    baseline = champion(players)
    arms = {"champion": baseline}
    for name in ("safe", "obsolete", "highest"):
        arms[name] = AdvancedEarlyShield(players, baseline, name)
    outcomes = {name: bytearray(n) for name in arms}
    changes = Counter()
    first = {}
    for i in range(n):
        seed = start + i
        hands = deal(players, Random(seed))
        traces = {}
        for name, policy in arms.items():
            win, hist = play(hands, policy, Random(seed+10_000_000),
                             trace=True, cards_per_turn=1)
            outcomes[name][i] = win
            traces[name] = hist
            if i < audit:
                assert (independent_replay(hands, hist)>10) == win
                assert all(len(moves) == players for _,moves,_ in hist)
        for name in ("safe", "obsolete", "highest"):
            assert not (outcomes["champion"][i] and not outcomes[name][i]), (
                "first-divergence dominance violation", players, name, seed)
            if traces[name] == traces["champion"]:
                continue
            changes[name] += 1
            base_hist = traces["champion"]
            new_hist = traces[name]
            r = next(r for r,(old,new) in enumerate(zip(base_hist,new_hist))
                     if old != new)
            assert base_hist[:r] == new_hist[:r]
            t,old_moves,_ = base_hist[r]
            new_moves = dict(new_hist[r][1])
            spent = Counter(v for _, moves, _ in base_hist[:r] for _,v in moves)
            divergence_count = 0
            for seat,value in old_moves:
                if value != new_moves[seat]:
                    divergence_count += 1
                    assert spent[value] == 2 and value >= t+players, (
                        players, name, seed, r, seat, value)
            assert divergence_count > 0
            assert not outcomes["champion"][i]
            if outcomes[name][i]:
                first.setdefault((name,"rescue"),seed)
    print("ADVANCED_EARLY_SHIELD", players,start,n,
          "champion",sum(outcomes["champion"]),flush=True)
    for name in ("safe","obsolete","highest"):
        r,l,d,h = paired(outcomes[name],outcomes["champion"])
        print("ADVANCED_EARLY_ARM",players,name,
              "wins",sum(outcomes[name]),"rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),
              "changed",changes[name],"first_rescue",first.get((name,"rescue")),
              flush=True)
    return outcomes


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=16)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
