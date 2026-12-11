"""H503 private-multiplicity certificate global self-blockage veto.

A player can monopolize an uncounted rank even when some copies remain:
all unplayed copies are in that one person's hand, possibly 2 or 3 of them.
If they play the unique last future rank v instead, that v is irretrievably
burned before the necessary rank r can count. Applies to 4/5/6 every round.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal,play,lowest_useful
from h476_independent_endgame_hamming_audit import replay
from h492_certified_rank_cascade import paired_p
from standard_champions import champion_standard

MODES=("champion","public_only","private_min","private_obsolete")
BLOCKS={n:(20409500000+n*10000,20409501000+n*10000) for n in (4,5,6)}
LIMIT={4:7,5:6,6:5}


def multiplicity_veto(mode,hand,target,history,proposal):
    """One seat's own hand + earlier public attributed plays, never another hand."""
    if mode not in MODES:raise ValueError("unsupported H503 mode")
    if mode=="champion" or len(hand)<2 or proposal<=target:
        return proposal,None
    old=Counter(v for _,row,_ in history for _,v in row)
    held=Counter(hand)
    if old[proposal]!=2: return proposal,None
    eligible=[r for r in held if target<=r<proposal and
              old[r]+held[r]==3]
    if mode=="public_only":
        eligible=[r for r in eligible if old[r]==2]
    if not eligible:return proposal,None
    r=min(eligible)
    obsolete=[v for v in hand if v<target]
    chosen=min(obsolete) if mode=="private_obsolete" and obsolete else r
    return chosen,{"prerequisite":r,"future":proposal,"owned_count":held[r],
                    "public_count":old[r]}


class MultiplicityVeto:
    def __init__(self,players,mode):
        assert players in BLOCKS and mode in MODES[1:]
        self.players,self.mode=players,mode
        self.champion=champion_standard(players)
        self.own_vetoed=set()
        self.changes=Counter()
        self.fallback=Counter()
        self.first_veto=None
    def __call__(self,hand,target,history,seat,rng):
        if seat in self.own_vetoed:
            self.fallback["own_seat_after_veto"]+=1
            return lowest_useful(hand,target,history,seat,rng)
        try:
            proposed=self.champion(hand,target,history,seat,rng)
        except (AssertionError,ValueError,IndexError,KeyError):
            self.fallback["local_undefined_posterior"]+=1
            return lowest_useful(hand,target,history,seat,rng)
        if proposed not in hand:
            raise AssertionError("champion selected unavailable card")
        chosen,certificate=multiplicity_veto(
            self.mode,hand,target,history,proposed)
        if certificate:
            self.own_vetoed.add(seat)
            self.changes["total"]+=1
            self.changes["seat_"+str(seat)]+=1
            self.changes["round_"+str(len(history)+1)]+=1
            self.changes["target_"+str(target)]+=1
            self.changes["prereq_"+str(certificate["prerequisite"])]+=1
            self.changes["future_"+str(certificate["future"])]+=1
            self.changes["owner_copies_"+str(certificate["owned_count"])]+=1
            self.changes["spent_obsolete_"+str(int(chosen<target))]+=1
            if self.first_veto is None:
                self.first_veto=(len(history),seat,target,
                                 certificate["prerequisite"],
                                 certificate["future"],
                                 certificate["owned_count"])
        return chosen


def trial(players,start,games=300):
    if players not in BLOCKS or start not in BLOCKS[players] or not 1<=games<=300:
        raise ValueError("H503 only frozen fresh original 300-deal cohorts")
    flags={m:bytearray(games) for m in MODES}
    observed=Counter()
    changes={m:Counter() for m in MODES[1:]}
    fallback={m:Counter() for m in MODES[1:]}
    witnesses={}
    for i in range(games):
        seed=start+i
        hands=deal(players,Random(seed))
        assert list(map(len,hands))==(
            [8,8,7,7] if players==4 else [30//players]*players)
        assert Counter(v for h in hands for v in h)==Counter(
            {r:3 for r in range(1,11)})
        hists={}
        for mode in MODES:
            policy=(champion_standard(players) if mode=="champion"
                    else MultiplicityVeto(players,mode))
            won,hist=play(hands,policy,Random(seed+10000000),
                          cards_per_turn=1,trace=True)
            assert replay(hands,hist,players)==won
            assert len(hist)<=LIMIT[players]
            assert won or len(hist)==LIMIT[players]
            hists[mode]=hist
            flags[mode][i]=int(won)
            if mode!="champion":
                changes[mode].update(policy.changes)
                fallback[mode].update(policy.fallback)
                if policy.first_veto:
                    observed[mode+"_veto_games"]+=1
                    proof=policy.first_veto
                    assert proof[2]<=proof[3]<proof[4]
                    assert 1<=proof[5]<=3
                    assert flags["champion"][i]==0,(
                       "original champion won despite private fatal rank proof",
                       players,seed,mode,proof)
                else:
                    assert hist==hists["champion"],(
                        "candidate changed without verified fatal veto",
                        players,seed,mode)
        for mode in MODES[1:]:
            if hists[mode]!=hists["champion"]:
                observed[mode+"_changed_games"]+=1
                witnesses.setdefault(mode+"_changed",seed)
                if flags[mode][i]>flags["champion"][i]:
                    witnesses.setdefault(mode+"_rescue",seed)
        if (i+1)%50==0:
            print("H503_PROGRESS",players,start,i+1,flush=True)
    wins={m:sum(flags[m]) for m in MODES}
    paired={}
    for mode in MODES[1:]:
        r=sum(a==1 and b==0 for a,b in zip(flags[mode],flags["champion"]))
        d=sum(a==0 and b==1 for a,b in zip(flags[mode],flags["champion"]))
        assert d==0,("fatal-action no-regression theorem broken",players,start,mode)
        paired[mode]={"rescues":r,"regressions":d,"net":r-d,
                      "paired_two_sided_p":paired_p(r,d)}
    result={"experiment":"H503","players":players,"start":start,
            "games":games,"wins":wins,"against_champion":paired,
            "changes":{m:dict(v) for m,v in changes.items()},
            "fallback":{m:dict(v) for m,v in fallback.items()},
            "observed":dict(observed),"witnesses":witnesses,
            "flags_hex":{m:bytes(x).hex() for m,x in flags.items()},
            "original_deal_replayed":True,
            "status":"frozen new original development; no championship holdouts"}
    print("H503_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=300)
    a=p.parse_args()
    trial(a.players,a.start,a.games)
