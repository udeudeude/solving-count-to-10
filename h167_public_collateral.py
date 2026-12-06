"""H167: rank-aware duplicate-backed SIX/FIVE/FOUR opening experiments.

LEGAL live actions: own hand, target, attributable public history, seat, and
a publicly fixed protocol. The omniscient last-two-round evaluator is OFFLINE.
This is a developmental opening-feasibility comparison, NOT a victory policy.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h148_target_fanout_standard import sponsors
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h152_obsolete_only_fanout import base_opening
from h153_duplicate_reserve import DuplicateReserveFanout
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from standard_champions import champion_standard

MODES = ("fresh_near", "monopoly_beacon", "beyond_span", "least_spent")
CONTROLS = {4:"reserve_triple_near", 5:"reserve_pair_crowded",
            6:"reserve_pair_crowded"}


def collateral_choice(hand, target, shown, active, mode):
    """Choose only a duplicated FUTURE rank; None means retain target.

    A reserve certificate is only one-round: one private copy survives this
    immediate sacrifice. It does not promise long-term feasibility.
    """
    if mode not in MODES or active < 1:
        raise ValueError("unknown rule or no active seats")
    counts = Counter(hand)
    backed = [v for v in counts if v > target and counts[v] >= 2]
    if mode == "fresh_near":
        choices = [v for v in backed if shown[v] == 0]
        return min(choices) if choices else None
    if mode == "monopoly_beacon":
        choices = [v for v in backed if shown[v] == 1]
        return min(choices) if choices else None
    if mode == "beyond_span":
        # Each simultaneous round contains at most 'active' unique ranks.
        # A rank >= target+active cannot be counted in THIS round.
        choices = [v for v in backed if v >= target + active]
        return max(choices) if choices else None
    # Spend a still-abundant duplicated rank ahead of one visibly depleted.
    return min(backed, key=lambda v:(shown[v],v)) if backed else None


@dataclass(frozen=True)
class PublicCollateral:
    players: int
    mode: str
    def __post_init__(self):
        if self.players not in CUT or self.mode not in MODES:
            raise ValueError("FOUR/FIVE/SIX STANDARD only")

    def __call__(self, hand, target, history, seat, rng):
        normal = base_opening(self.players)(
            hand, target, history, seat, rng)
        if len(history) >= CUT[self.players] or normal != target:
            return normal
        shown = Counter(v for _t, moves, _a in history for _s,v in moves)
        outside = 3 - shown[target] - hand.count(target)
        if outside < 0:
            raise AssertionError("more than three target copies")
        if outside == 0 or (self.players == 5 and outside < 2):
            return normal
        fanout = 3 if self.players == 4 else 2
        if seat in sponsors(target, len(history), self.players, fanout):
            return normal
        obsolete = [v for v in set(hand) if v < target]
        if obsolete:
            return min(obsolete)
        # All remaining cards must be physical and not provide an opponent's
        # hidden cards. The selected reserve copy is in this same hand.
        chosen = collateral_choice(hand, target, shown, self.players, self.mode)
        return normal if chosen is None else chosen


def cohort(players, start, count, audit=6):
    if players not in CUT or count < 2 or not 0 <= audit <= count:
        raise ValueError("4/5/6 and n>=2 with valid audit")
    policies = {"champion_opening": champion_standard(players),
                "h153_control": DuplicateReserveFanout(
                    players, CONTROLS[players])}
    policies.update({mode:PublicCollateral(players,mode) for mode in MODES})
    possible = {key:bytearray(count) for key in policies}
    stats = Counter()
    witnesses = {}
    reference = CONTROLS[players]
    for index in range(count):
        seed = start+index
        hands = deal(players,Random(seed))
        assert tuple(map(len,hands)) == (
            (8,8,7,7) if players==4 else (30//players,)*players)
        histories = {}
        for name,policy in policies.items():
            target, history, residual = opening_only(hands,players,policy)
            feasible = omniscient_two_rounds(target,residual)
            dead = fatal_public_rank(target,history)
            assert not dead or not feasible
            possible[name][index] = feasible
            histories[name] = history
            stats[name+"_physical_feasible"] += int(feasible)
            stats[name+"_fatal_public"] += int(dead)
            stats[name+"_won_by_cutoff"] += int(target>10)
            if index<audit:
                won, trace = play(hands,policy,Random(seed+10000000),
                                  trace=True,cards_per_turn=1)
                assert trace[:len(history)] == history
                assert (independent_replay(hands,trace)>10)==won
                assert not won or feasible
                for round_index,(_t,moves,_a) in enumerate(trace):
                    assert tuple(seat for seat,_v in moves)==tuple(
                        seat for seat,h in enumerate(hands)
                        if len(h)>round_index)
        # The confirmed champions' first CUT rounds are exactly their
        # frozen opening rules, including H154/H156 reserve corrections.
        if players in (4,5):
            assert histories["champion_opening"]==histories["h153_control"]
        for name in MODES:
            if histories[name] != histories["h153_control"]:
                stats[name+"_changed"] += 1
                witnesses.setdefault(name+"_changed", seed)
            if possible[name][index] and not possible["champion_opening"][index]:
                witnesses.setdefault(name+"_rescued",seed)
            if possible["champion_opening"][index] and not possible[name][index]:
                witnesses.setdefault(name+"_destroyed",seed)
        if (index+1)%500 == 0:
            print("H167_PROGRESS",players,start,index+1,
                  {k:sum(v[:index+1]) for k,v in possible.items()},
                  flush=True)
    print("H167_OPENING",players,start,count,
          "oracle",{k:sum(v) for k,v in possible.items()},
          "metrics",dict(stats),"witnesses",witnesses,flush=True)
    for mode in MODES:
        for control in ("champion_opening","h153_control"):
            rescue,loss,diff,half=paired(possible[mode],possible[control])
            print("H167_PAIRED",players,start,count,mode,"vs",control,
                  "rescues",rescue,"losses",loss,
                  "delta_pp",round(diff,6),"half95_pp",round(half,6),
                  flush=True)
    return possible


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int)
    ap.add_argument("count",type=int)
    ap.add_argument("--audit",type=int,default=6)
    a=ap.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
