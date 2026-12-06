"""H152: target collision control with a zero-future-card tax.

Every live decision uses only OWN cards, attributable prior public plays,
current target, player seat and agreed fixed public scheme. No omniscience.
All counterfactual hands and exact feasibility are confined to offline audit.
Changed opening does NOT reuse incumbent policy-conditioned endgame weights.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h139_coherent_collision_standard import CoherentCollisionStandard
from h148_target_fanout_standard import sponsors
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from standard_champions import champion_standard

MODES = ("obsolete_pair", "obsolete_triple", "crowded_pair")


def base_opening(players):
    return CoherentCollisionStandard(
        players, "last" if players == 5 else "untouched")


@dataclass(frozen=True)
class ObsoleteOnlyFanout:
    players: int
    mode: str

    def __post_init__(self):
        if self.players not in CUT or self.mode not in MODES:
            raise ValueError("registered FOUR/FIVE/SIX one-card variants only")

    def __call__(self, hand, target, history, seat, rng):
        original = base_opening(self.players)(
            hand, target, history, seat, rng)
        if (len(history) >= CUT[self.players] or original != target
                or target not in hand):
            return original
        shown = Counter(v for _before, moves, _after in history
                        for _p, v in moves)
        unseen = 3 - shown[target]
        own = hand.count(target)
        assert 1 <= own <= unseen
        # Exact PRIVATE monopoly certificate: no other player holds target.
        # It certifies a singleton current-target play, not global optimality.
        if own == unseen:
            return original
        outside = unseen - own
        if self.mode == "crowded_pair" and outside < 2:
            return original
        fanout = 3 if self.mode == "obsolete_triple" else 2
        if seat in sponsors(target, len(history), self.players, fanout):
            return original
        # The essential H152 change: NEVER spend a still-needed future rank
        # merely to reduce target-card collisions. Yield only obsolete stock.
        obsolete = [v for v in hand if v < target]
        return min(obsolete) if obsolete else original


def arms(players):
    if players not in CUT:
        raise ValueError("FOUR/FIVE/SIX STANDARD only")
    return {"baseline": base_opening(players),
            **{m: ObsoleteOnlyFanout(players, m) for m in MODES}}


def cohort(players, start, n, audit=12, live=100):
    if (players not in CUT or n < 2 or not 0 <= audit <= live <= n):
        raise ValueError("invalid count/cohort/live-audit")
    policies = arms(players)
    ceilings = {name: bytearray(n) for name in policies}
    victories = {name: bytearray(live) for name in policies}
    counts = Counter()
    witnesses = {}
    for i in range(n):
        seed = start + i
        hands = deal(players, Random(seed))
        prefixes = {}
        for name, policy in policies.items():
            target, history, residual = opening_only(hands, players, policy)
            possible = omniscient_two_rounds(target, residual)
            fatal = fatal_public_rank(target, history)
            assert not fatal or not possible
            ceilings[name][i] = possible
            counts[name + "_public_death"] += int(fatal)
            counts[name + "_early_win"] += int(target > 10)
            prefixes[name] = history
            if i < live:
                won, trace = play(hands, policy, Random(seed+10000000),
                                  trace=True, cards_per_turn=1)
                victories[name][i] = won
                assert trace[:len(history)] == history
                if i < audit or history != prefixes["baseline"]:
                    assert (independent_replay(hands, trace) > 10) == won
                assert not won or possible
        assert tuple(map(len, hands)) == (
            (8, 8, 7, 7) if players == 4
            else (30 // players,) * players)
        if i < audit:
            won, trace = play(hands, champion_standard(players),
                              Random(seed+10000000), trace=True,
                              cards_per_turn=1)
            assert trace[:len(prefixes["baseline"])] == prefixes["baseline"]
            assert (independent_replay(hands, trace) > 10) == won
        for name in MODES:
            if prefixes[name] != prefixes["baseline"]:
                counts[name + "_changed_opening"] += 1
                witnesses.setdefault(name + "_changed", seed)
            if ceilings[name][i] and not ceilings["baseline"][i]:
                witnesses.setdefault(name + "_rescued_feasibility", seed)
            if ceilings["baseline"][i] and not ceilings[name][i]:
                witnesses.setdefault(name + "_destroyed_feasibility", seed)
            if i < live:
                if victories[name][i] and not victories["baseline"][i]:
                    witnesses.setdefault(name + "_rescued_game", seed)
                if victories["baseline"][i] and not victories[name][i]:
                    witnesses.setdefault(name + "_lost_game", seed)
        if (i+1) % 500 == 0:
            print("H152_PROGRESS", players, start, i+1,
                  {k: sum(v[:i+1]) for k,v in ceilings.items()}, flush=True)
    print("H152_RESULT", players, start, n, "live", live,
          "feasible", {k: sum(v) for k,v in ceilings.items()},
          "actual_anonymous_wins", {k: sum(v) for k,v in victories.items()},
          "stats", dict(counts), "witnesses", witnesses, flush=True)
    for name in MODES:
        r,l,d,h = paired(ceilings[name], ceilings["baseline"])
        rw,lw,dw,hw = paired(victories[name], victories["baseline"])
        print("H152_PAIRED", players, start, name,
              "oracle_rescued", r, "oracle_destroyed", l,
              "oracle_delta_pp", round(d,6), "oracle_half95_pp", round(h,6),
              "game_rescued", rw, "game_lost", lw,
              "game_delta_pp", round(dw,6),
              "game_half95_pp", round(hw,6), flush=True)
    return ceilings, victories


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4,5,6))
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=12)
    p.add_argument("--live", type=int, default=100)
    a = p.parse_args()
    cohort(a.players, a.start, a.count, a.audit, a.live)
