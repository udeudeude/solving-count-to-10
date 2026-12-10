"""H412 retrospective causal oracle for H410's legally changed terminal plays.

TRUE residual private hands enter ONLY this offline forensic audit, never the
live policies. Unlike a policy's Bayesian belief, the oracle has omniscient
access solely to establish mathematical physical possibility after a prefix.
Original H410 development deals are reused for DIAGNOSIS, not confirmation.
"""
import argparse,json
from collections import Counter
from itertools import product
from random import Random
from anonymous_terminal_standard import CUT,advance
from game import deal,play
from final_round_reservation import independent_replay
from h410_terminal_dominance import H410Fence,STARTS
from standard_champions import champion_standard

def tail_win(players,target,hands,choices):
    first=Counter(choices)
    after=advance(target,tuple(first[v] for v in range(1,11)))
    if after>10 or players==4: return after>10
    final=Counter()
    for hand,chosen in zip(hands,choices):
        residual=list(hand);residual.remove(chosen)
        assert len(residual)==1
        final[residual[0]]+=1
    return advance(after,tuple(final[v] for v in range(1,11)))>10

def physical_oracle(players,physical,public,old,new):
    """Enumerate all genuine seat-level plays; no hypothetical hand leak."""
    hands=[list(h) for h in physical]
    for _t,moves,_a in public:
        for seat,rank in moves:hands[seat].remove(rank)
    assert tuple(map(len,hands))=={4:(2,2,1,1),5:(2,)*5,6:(2,)*6}[players]
    old_moves=dict(old);new_moves=dict(new)
    changed=tuple(s for s in range(players) if old_moves[s]!=new_moves[s])
    assert changed
    possibilities=[tuple(sorted(set(h))) for h in hands]
    total=allwin=oldfix=newfix=0
    for selection in product(*possibilities):
        total+=1
        if not tail_win(players,public[-1][2],hands,selection):continue
        allwin+=1
        oldfix+=int(all(selection[s]==old_moves[s] for s in changed))
        newfix+=int(all(selection[s]==new_moves[s] for s in changed))
    assert newfix>=oldfix,("physical dominance must preserve all old choices")
    return dict(joint_options=total,oracle_winning=allwin,
                forced_old_winning=oldfix,forced_new_winning=newfix,
                changed_seats=len(changed))

def cohort(players,start,games=300,audit=None):
    if audit is None: audit=games
    if players not in STARTS or start not in STARTS[players] or not 2<=games<=300:
        raise ValueError("only frozen, previously consumed H410 development")
    stats=Counter();first={}
    changed=[]
    for k in range(games):
        seed=start+k
        physical=deal(players,Random(seed))
        policies=(champion_standard(players),H410Fence(players))
        traces=[];wins=[]
        for policy in policies:
            w,h=play(physical,policy,Random(seed+10000000),
                      cards_per_turn=1,trace=True)
            traces.append(h);wins.append(int(w))
            if k<audit: assert (independent_replay(physical,h)>10)==w
        assert traces[0][:CUT[players]]==traces[1][:CUT[players]]
        assert not(wins[0] and not wins[1])
        stats["control_wins"]+=wins[0]
        stats["dominance_wins"]+=wins[1]
        if traces[0]==traces[1]:continue
        public=traces[0][:CUT[players]]
        before,old,_after=traces[0][CUT[players]]
        before2,new,_after2=traces[1][CUT[players]]
        assert before==before2
        audit_record=physical_oracle(players,physical,public,old,new)
        changed.append(dict(seed=seed,control_won=wins[0],
                            dominance_won=wins[1],**audit_record))
        stats["changed_positions"]+=1
        for name,criterion in (
            ("oracle_impossible",audit_record["oracle_winning"]==0),
            ("oracle_possible",audit_record["oracle_winning"]>0),
            ("forced_guard_impossible",audit_record["forced_new_winning"]==0),
            ("forced_guard_possible",audit_record["forced_new_winning"]>0),
            ("old_action_compatible",audit_record["forced_old_winning"]>0),
            ("new_only_compatible",audit_record["forced_new_winning"]>
                                         audit_record["forced_old_winning"])):
            if criterion:
                stats[name]+=1;first.setdefault(name,seed)
        stats["additional_winning_assignments"]+=(
            audit_record["forced_new_winning"]-
            audit_record["forced_old_winning"])
        if (k+1)%50==0: print("H412_PROGRESS",players,start,k+1,flush=True)
    result=dict(experiment="H412",players=players,start=start,games=games,
      stats=dict(stats),first_witnesses=first,changed_positions=changed,
      source_independent_replay=(audit==games),
      caveat="Retrospective OMNISCIENT FORENSIC ORACLE only, never live strategy; H410 development deals reused, NOT new holdouts.")
    print("H412_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--players",type=int,choices=(4,5,6),required=True)
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=300)
    a=ap.parse_args()
    cohort(a.players,a.start,a.games)
