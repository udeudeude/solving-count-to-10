"""H501 global certificate veto: counterintuitive one-player private knowledge.

If one seat holds final copies of r and v (target <= r < v), playing v
instead of r is guaranteed to lose the original game. This applies to
ANY round; an opening alteration cannot regress an otherwise winning
champion, provided the first divergence is such a veto.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play, lowest_useful
from h476_independent_endgame_hamming_audit import replay
from h492_certified_rank_cascade import paired_p
from standard_champions import champion_standard

MODES=("champion","earliest_prerequisite","latest_prerequisite","defer_if_obsolete")
BLOCKS={n:(20409400000+n*10000,20409401000+n*10000) for n in (4,5,6)}
LIMIT={4:7,5:6,6:5}


def certified_veto(mode, hand, target, history, proposal):
    """A legal own-hand/public-history proof, with no teammate-hand access."""
    if mode not in MODES: raise ValueError("unknown H501 mode")
    if (mode=="champion" or len(hand)<2 or proposal<=target):
        return proposal,None
    public=Counter(v for _,row,_ in history for _,v in row)
    if public[proposal]!=2: return proposal,None
    gaps=[r for r in set(hand) if target<=r<proposal and public[r]==2]
    if not gaps: return proposal,None
    if mode=="latest_prerequisite":r=max(gaps)
    else:r=min(gaps)
    obsolete=[v for v in hand if v<target]
    chosen=(min(obsolete) if mode=="defer_if_obsolete" and obsolete
            else r)
    return chosen,{"blocker":r,"future":proposal,"spent":chosen}


class GlobalPrivateVeto:
    def __init__(self, players, mode):
        assert players in BLOCKS and mode in MODES[1:]
        self.players,self.mode=players,mode
        self.champion=champion_standard(players)
        # Each player may remember ONLY that player's own previous action.
        # No seat consults another seat's memory.
        self.own_vetoed=set()
        self.changes=Counter()
        self.fallback=Counter()
        self.first_veto=None
    def __call__(self, hand, target, history, seat, rng):
        if seat in self.own_vetoed:
            self.fallback["own_seat_after_veto"]+=1
            return lowest_useful(hand,target,history,seat,rng)
        try:
            proposal=self.champion(hand,target,history,seat,rng)
        except (AssertionError,ValueError,IndexError,KeyError):
            # Local exception only; never reading another seat's private state.
            self.fallback["local_undefined_posterior"]+=1
            return lowest_useful(hand,target,history,seat,rng)
        if proposal not in hand:
            raise AssertionError("champion proposed physically absent card")
        chosen,witness=certified_veto(self.mode,hand,target,history,proposal)
        if witness is not None:
            self.own_vetoed.add(seat)
            self.changes["total"]+=1
            self.changes["seat_"+str(seat)]+=1
            self.changes["round_"+str(len(history)+1)]+=1
            self.changes["target_"+str(target)]+=1
            self.changes["blocker_"+str(witness["blocker"])]+=1
            self.changes["future_"+str(witness["future"])]+=1
            self.changes["spent_obsolete_"+str(int(chosen<target))]+=1
            if self.first_veto is None:
                self.first_veto=(len(history),seat,target,
                                 witness["blocker"],witness["future"])
        return chosen


def trial(players,start,games=300):
    if players not in BLOCKS or start not in BLOCKS[players] or not 1<=games<=300:
        raise ValueError("H501 frozen original development blocks only")
    flags={m:bytearray(games) for m in MODES}
    observations=Counter()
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
        histories={}
        for mode in MODES:
            policy=(champion_standard(players) if mode=="champion"
                    else GlobalPrivateVeto(players,mode))
            won,hist=play(hands,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            assert replay(hands,hist,players)==won
            assert won or len(hist)==LIMIT[players]
            assert len(hist)<=LIMIT[players]
            assert all(tuple(seat for seat,_ in row)==tuple(range(players))
                       for _,row,_ in hist)
            histories[mode]=hist
            flags[mode][i]=int(won)
            if mode!="champion":
                changes[mode].update(policy.changes)
                fallback[mode].update(policy.fallback)
                if policy.first_veto:
                    observations[mode+"_first_veto_games"]+=1
                    first=policy.first_veto
                    assert first[2]<=first[3]<first[4]
                    assert flags["champion"][i]==0,(
                        "theorem violation: baseline champion won after fatal veto",
                        players,seed,mode,first)
                else:
                    assert hist==histories["champion"],(
                        "non-gate divergence",players,seed,mode)
        for mode in MODES[1:]:
            if histories[mode]!=histories["champion"]:
                observations[mode+"_changed_games"]+=1
                witnesses.setdefault(mode+"_changed",seed)
                if flags[mode][i]>flags["champion"][i]:
                    witnesses.setdefault(mode+"_rescue",seed)
        if (i+1)%50==0:
            print("H501_PROGRESS",players,start,i+1,flush=True)
    wins={m:sum(flags[m]) for m in MODES}
    pairs={}
    for mode in MODES[1:]:
        r=sum(a==1 and b==0 for a,b in zip(flags[mode],flags["champion"]))
        d=sum(a==0 and b==1 for a,b in zip(flags[mode],flags["champion"]))
        assert d==0,("H501 no-regression theorem falsified",players,start,mode)
        pairs[mode]={"rescues":r,"regressions":d,"net":r-d,
                     "paired_two_sided_p":paired_p(r,d)}
    result={"experiment":"H501","players":players,"start":start,
            "games":games,"wins":wins,"against_champion":pairs,
            "changes":{m:dict(v) for m,v in changes.items()},
            "fallback":{m:dict(v) for m,v in fallback.items()},
            "observed":dict(observations),"witnesses":witnesses,
            "flags_hex":{m:bytes(x).hex() for m,x in flags.items()},
            "original_deal_replayed":True,
            "status":"frozen new original development; untouched holdouts"}
    print("H501_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=300)
    a=p.parse_args()
    trial(a.players,a.start,a.games)
