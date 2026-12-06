"""H153: decentralized collision-yield by spending a DUPLICATE-BACKED rank.

At target=1 there are no obsolete cards. H152's cost-free-yield idea
therefore cannot act in the hardest SIX early round. A future rank present at
least twice in the acting hand can be spent while preserving a guaranteed
unplayed copy in THAT hand (only for this immediate round). This is a
private reserve certificate, not proof of full-game optimality.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h148_target_fanout_standard import TargetFanout, sponsors
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h152_obsolete_only_fanout import base_opening
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

MODES = ("reserve_pair_near", "reserve_pair_far",
         "reserve_triple_near", "reserve_pair_crowded")


@dataclass(frozen=True)
class DuplicateReserveFanout:
    players: int
    mode: str

    def __post_init__(self):
        if self.players not in CUT or self.mode not in MODES:
            raise ValueError("only registered 4/5/6 STANDARD duplicate-reserve modes")

    def __call__(self, hand, target, history, seat, rng):
        normal = base_opening(self.players)(
            hand, target, history, seat, rng)
        if len(history) >= CUT[self.players] or normal != target:
            return normal
        shown = Counter(v for _t, moves, _u in history
                        for _p, v in moves)
        outside = 3 - shown[target] - hand.count(target)
        assert outside >= 0
        # If the acting hand owns every unplayed copy of target,
        # nobody else can provide the next increment this round.
        if outside == 0:
            return normal
        if self.mode == "reserve_pair_crowded" and outside < 2:
            return normal
        fanout = 3 if self.mode == "reserve_triple_near" else 2
        if seat in sponsors(target, len(history), self.players, fanout):
            return normal
        obsolete = sorted(set(v for v in hand if v < target))
        if obsolete:
            return obsolete[0]
        count = Counter(hand)
        backed = sorted(v for v,k in count.items()
                        if v > target and k >= 2)
        if not backed:
            return normal
        # After this play, the acting hand retains >=1 future-rank copy.
        # It can be consumed later, so this is only a ONE-ROUND guarantee.
        return backed[-1] if self.mode == "reserve_pair_far" else backed[0]


def arms(players):
    if players not in CUT:
        raise ValueError("primary STANDARD only")
    return {"baseline":base_opening(players),
            "unguarded_pair":TargetFanout(players,"pair_relay"),
            **{name:DuplicateReserveFanout(players,name) for name in MODES}}


def cohort(players, start, n, audit=12, live=100):
    if players not in CUT or n < 2 or not 0 <= audit <= live <= n:
        raise ValueError("valid development experiment only")
    policies = arms(players)
    oracle = {name:bytearray(n) for name in policies}
    real = {name:bytearray(live) for name in policies}
    stats = Counter()
    witnesses = {}
    for i in range(n):
        seed = start+i
        hands = deal(players,Random(seed))
        summaries = {}
        for name,policy in policies.items():
            target,hist,remain = opening_only(hands,players,policy)
            viable = omniscient_two_rounds(target,remain)
            oracle[name][i] = viable
            dead = fatal_public_rank(target,hist)
            assert not dead or not viable
            stats[name+"_public_fatal"] += int(dead)
            stats[name+"_already_won"] += int(target>10)
            summaries[name] = hist
            if i<live:
                win,trace=play(hands,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                real[name][i] = win
                assert trace[:len(hist)] == hist
                if i<audit or hist != summaries["baseline"]:
                    assert (independent_replay(hands,trace)>10)==win
                assert not win or viable
                for r,(_target,moves,_after) in enumerate(trace):
                    assert tuple(p for p,_v in moves)==tuple(
                         p for p,h in enumerate(hands) if len(h)>r)
        assert tuple(map(len,hands))==(
            (8,8,7,7) if players==4 else (30//players,)*players)
        for name in ("unguarded_pair",*MODES):
            if summaries[name]!=summaries["baseline"]:
                stats[name+"_changed"]+=1
                witnesses.setdefault(name+"_changed",seed)
            if oracle[name][i] and not oracle["baseline"][i]:
                witnesses.setdefault(name+"_oracle_rescue",seed)
            if oracle["baseline"][i] and not oracle[name][i]:
                witnesses.setdefault(name+"_oracle_loss",seed)
            if i<live:
                if real[name][i] and not real["baseline"][i]:
                    witnesses.setdefault(name+"_game_rescue",seed)
                if real["baseline"][i] and not real[name][i]:
                    witnesses.setdefault(name+"_game_loss",seed)
        if (i+1)%500==0:
            print("H153_PROGRESS",players,start,i+1,
                  {k:sum(v[:i+1]) for k,v in oracle.items()},flush=True)
    print("H153_RESULT",players,start,n,"live",live,
          "oracle",{k:sum(v) for k,v in oracle.items()},
          "anonymous_games",{k:sum(v) for k,v in real.items()},
          "stats",dict(stats),"witnesses",witnesses,flush=True)
    for name in ("unguarded_pair",*MODES):
        r,l,d,h=paired(oracle[name],oracle["baseline"])
        rr,ll,dd,hh=paired(real[name],real["baseline"])
        print("H153_PAIRED",players,start,name,
              "oracle_rescues",r,"oracle_losses",l,
              "oracle_delta_pp",round(d,6),
              "oracle_half95_pp",round(h,6),
              "game_rescues",rr,"game_losses",ll,
              "game_delta_pp",round(dd,6),
              "game_half95_pp",round(hh,6),flush=True)
    return oracle, real


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=12)
    p.add_argument("--live",type=int,default=100)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit,a.live)
