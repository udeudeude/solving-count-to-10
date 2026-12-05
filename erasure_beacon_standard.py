"""One-round, zero-error PUBLIC ERASURE beacon using obsolete cards 1 and 2.

Proof: if sender lacks at least one codeword but has >=4 physical cards,
a non-codeword exists (only 3 copies of each codeword in the deck).
It emits 1 or 2 ONLY when it holds both, the public target exceeds 2,
and its normal action was already obsolete. Otherwise it emits a
non-codeword, so public receivers never mistake an erasure for a bit.

This is a LEGAL local sender and decoder; evaluation here is intentionally
OPENING-ONLY. Existing Bayes endgames cannot be reused on a changed opening
without conditioning the posterior on this beacon protocol. No reported
success frequencies are full-game performance estimates.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse

from game import deal,play,lowest_useful
from final_round_reservation import independent_replay
from timing_channel_capacity import reference


@dataclass(frozen=True)
class ErasureBeacon:
    base: object
    players: int
    seat: int = 0
    round_index: int = 1
    marker: int = 6

    def __post_init__(self):
        if self.players not in (4,5,6):
            raise ValueError("STANDARD only")
        if not 0 <= self.seat < self.players or self.round_index < 0:
            raise ValueError("invalid publicly nominated sender/round")
        if self.marker in (1,2):
            raise ValueError("marker must differ from codewords")

    def __call__(self,hand,target,history,player,rng):
        old=self.base(hand,target,history,player,rng)
        if (player!=self.seat or len(history)!=self.round_index
                or target<3 or len(hand)<4 or old>=target):
            return old
        if 1 in hand and 2 in hand:
            return 1 if self.marker in hand else 2
        # If old was a codeword, force an unmistakable erasure. The
        # alternative exists because one missing codeword and at least
        # four cards imply at least one non-codeword physical card.
        if old in (1,2):
            outside=sorted(v for v in hand if v not in (1,2))
            assert outside, "three-copy finite-deck erasure theorem violated"
            return outside[0]
        return old


def decode(public_history,players,seat=0,round_index=1):
    """Read a bit or erasure from public attributable play ONLY.

    The sender's hand size is determined publicly by initial distribution
    and completed rounds. No inspection of private opponent hands occurs.
    """
    if players not in (4,5,6) or seat<0 or seat>=players:
        raise ValueError("invalid group")
    starting=(8 if seat<2 else 7) if players==4 else 30//players
    if round_index >= len(public_history) or starting-round_index<4:
        return None
    before,moves,_=public_history[round_index]
    if before<3:
        return None
    played=dict(moves).get(seat)
    return ({1:1,2:0}).get(played)


def prefix_policy(base,round_index):
    """Keep a real source-engine one-card trace, with unmodeled suffix neutral.

    The suffix uses a public/local deterministic fallback for this
    opening-only diagnostic; it is NOT an evaluated championship strategy.
    """
    def choose(hand,target,history,player,rng):
        if len(history)<=round_index:
            return base(hand,target,history,player,rng)
        return lowest_useful(hand,target,history,player,rng)
    return choose


def cohort(players,start,count,seat=0,round_index=1,marker=6,audit=20):
    baseline=reference(players)
    beacon=ErasureBeacon(baseline,players,seat,round_index,marker)
    base_prefix=prefix_policy(baseline,round_index)
    coded_prefix=prefix_policy(beacon,round_index)
    stats=Counter()
    first={}
    for i in range(count):
        seed=start+i
        physical=deal(players,Random(seed))
        oldwin,old=play(physical,base_prefix,Random(seed+10_000_000),True,1)
        newwin,new=play(physical,coded_prefix,Random(seed+10_000_000),True,1)
        if i<audit:
            assert (independent_replay(physical,old)>10)==oldwin
            assert (independent_replay(physical,new)>10)==newwin
            assert all(len(moves)==players for _,moves,_ in new[:round_index+1])
        assert old[:round_index]==new[:round_index]
        if len(old)<=round_index:
            assert old[-1][2]>10 and new[-1][2]>10
            stats["won_before_beacon"]+=1
            continue
        before,omoves,_=old[round_index]
        _,nmoves,_=new[round_index]
        normal=dict(omoves)[seat]
        published=dict(nmoves)[seat]
        initial=list(physical[seat])
        for _,moves,_ in old[:round_index]:
            initial.remove(dict(moves)[seat])
        room=(before>=3 and len(initial)>=4)
        can_signal=(room and normal<before and 1 in initial and 2 in initial)
        message=decode(new,players,seat,round_index)
        stats["all_deals"]+=1
        if before>=3:stats["target_already_three"]+=1
        if room:stats["eligible_public_slot"]+=1
        if room and normal<before:stats["baseline_obsolete_action"]+=1
        if room and 1 in initial and 2 in initial:
            stats["both_codewords_in_inventory"]+=1
        if can_signal:
            stats["sent_bits"]+=1
            # Outside diagnostic only: study whether a proposed private
            # marker carries actual conditional entropy in signal-capable
            # hands. None of these other private values reaches a player.
            for value in range(3,11):
                stats[f"potential_marker_{value}"]+=int(value in initial)
            expected=int(marker in initial)
            assert message==expected, ("false public signal",players,seed)
            assert published==(1 if expected else 2)
            assert new[round_index][2]==old[round_index][2], (
                "not zero immediate counting cost",players,seed)
            stats["sent_one" if expected else "sent_zero"]+=1
            first.setdefault("signal",(seed,seat,round_index,before,normal,published))
        else:
            assert message is None,("false-positive decode",players,seed,message)
            stats["erasures"]+=1
            if room and normal in (1,2):
                stats["replaced_false_codeword_with_sentinel"]+=1
                assert published not in (1,2)
                first.setdefault("sentinel",(seed,normal,published,before))
        if old[round_index][2]!=new[round_index][2]:
            stats["changed_immediate_progress"]+=1
            first.setdefault("changed_progress",(seed,normal,published,before))
        if old[round_index][1]!=new[round_index][1]:
            stats["changed_sender_play"]+=1
    print("ERASURE_BEACON",players,start,count,
          "seat",seat,"round",round_index,"marker",marker,
          "metrics",dict(stats),"first",first,flush=True)
    if stats["sent_bits"]:
        print("ERASURE_MARKER_SCREEN",players,start,count,
              "signals",stats["sent_bits"],"marker_presence",
              {v:stats[f"potential_marker_{v}"] for v in range(3,11)},
              flush=True)
    return stats


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--seat",type=int,default=0)
    parser.add_argument("--round",type=int,default=1,dest="round_index")
    parser.add_argument("--audit",type=int,default=20)
    a=parser.parse_args()
    cohort(a.players,a.start,a.count,a.seat,a.round_index,audit=a.audit)
