"""H421 original-deck private pivotality census and last-copy pull experiment.

Only the retrospective oracle inspects others' hidden cards. The live
H421Pull policy receives own hand, public attributable history and seat.
"""
import argparse, json
from collections import Counter
from itertools import product
from math import comb
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h417_joint_switch_radius_standard import exact_tail_win
from h382_rank_slot_certificate_standard import monopolized_necessary
from h390_private_time_windows import private_certificate

CUT={4:5,5:4,6:3}
ROUNDS={4:7,5:6,6:5}
STARTS={4:(20405840000,20405841000),
        5:(20405850000,20405851000),
        6:(20405860000,20405861000)}
GAMES=300

def advance(target,actions):
    c=Counter(actions)
    while target<=10 and c[target]==1:target+=1
    return target

def four_sixth_win(target,hands,sixth):
    """Can this exact sixth choice be followed by SOME legal winning seventh?"""
    if tuple(map(len,hands))!=(3,3,2,2):
        raise ValueError("FOUR requires 3/3/2/2 at sixth")
    if any(v not in h for v,h in zip(sixth,hands)):
        raise ValueError("unavailable physical rank")
    after=advance(target,sixth)
    if after>10:return True
    rem=[list(h) for h in hands]
    for s,v in enumerate(sixth):rem[s].remove(v)
    assert tuple(map(len,rem))==(2,2,1,1)
    return any(advance(after,last)>10 for last in
               product(*(sorted(set(h)) for h in rem)))

def tail_win(players,target,hands,actions):
    if players==4:return four_sixth_win(target,hands,actions)
    return exact_tail_win(players,target,hands,actions)

class H421Pull:
    """Live legal penultimate last-copy target preemption, not a theorem of win."""
    def __init__(self,players,reference=None):
        if players not in CUT:raise ValueError("4/5/6 STANDARD only")
        self.players=players
        self.reference=champion_standard(players) if reference is None else reference
        self.own_deviation={}
    def __call__(self,hand,target,history,seat,rng):
        if self.players==4 and len(history)==6 and self.own_deviation.get(seat):
            return min(hand)
        try:
            old=self.reference(hand,target,history,seat,rng)
        except (AssertionError,ValueError):
            if self.players==4 and len(history)==6:
                # Other seat may have changed H384's opening likelihood.
                # Fixed fallback is a legal predeclared instruction, NOT a posterior.
                return min(hand)
            raise
        if len(history)==CUT[self.players] and target<=10 and target in hand and old!=target:
            spent=Counter(v for _before,moves,_after in history for _,v in moves)
            if spent[target]==2:
                self.own_deviation[seat]=True
                return target
        return old

def compare(a,b):
    r=sum(x and not y for x,y in zip(a,b))
    l=sum(y and not x for x,y in zip(a,b))
    n=len(a);m=r+l;d=(r-l)/n
    p=1. if m==0 else min(1.,2*sum(comb(m,k) for k in range(min(r,l)+1))/2**m)
    half=196*max(0.,((r+l)/n-d*d)/(n-1))**.5 if n>1 else 0.
    return dict(rescues=r,regressions=l,delta_pp=100*d,
                approx_half95_pp=half,exact_two_sided_p=p)

def forensic(players,original,history,won):
    """Offline omniscient truth only. Never called by playable H421Pull."""
    cut=CUT[players]
    if len(history)<=cut:
        assert won
        return dict(early=True)
    prefix=history[:cut]
    target=prefix[-1][2]
    rem=[list(h) for h in original]
    for _before,moves,_after in prefix:
        for s,v in moves:rem[s].remove(v)
    assert tuple(map(len,rem))==((3,3,2,2) if players==4 else (2,)*players)
    incumbent=tuple(v for _,v in history[cut][1])
    success=lambda a:tail_win(players,target,rem,a)
    feasible=any(success(a) for a in product(*(sorted(set(h)) for h in rem)))
    post=success(incumbent)
    assert not won or post
    if players!=4:assert post==won
    spent=Counter(v for _before,moves,_after in prefix for _,v in moves)
    flips=[]
    for s,hand in enumerate(rem):
        necessary=monopolized_necessary(hand,target,prefix)
        cert=private_certificate(target,necessary,players,2)
        for v in sorted(set(hand)):
            if v==incumbent[s]:continue
            test=list(incumbent);test[s]=v
            if success(tuple(test)):
                flips.append(dict(seat=s,from_rank=incumbent[s],to_rank=v,
                  last_target=(v==target and spent[target]==2),
                  monopoly=(v in necessary),
                  time_forced=(cert["status"]=="forced" and cert["forced_now"]==v)))
    pull_opportunities=sum(int(target in h and incumbent[s]!=target and
                                spent[target]==2) for s,h in enumerate(rem))
    return dict(early=False,feasible=feasible,post=post,flips=flips,
                pull_opportunities=pull_opportunities,target=target,
                incumbent=incumbent)

def cohort(players,start,games=GAMES):
    if players not in STARTS or start not in STARTS[players] or not 2<=games<=GAMES:
        raise ValueError("only frozen original-development blocks")
    names=("champion","pull","oracle","post","single")
    flags={k:bytearray(games) for k in names}
    counts=Counter();witnesses={}
    for i in range(games):
        seed=start+i
        original=deal(players,Random(seed))
        assert tuple(map(len,original))==((8,8,7,7) if players==4 else (30//players,)*players)
        assert Counter(v for h in original for v in h)==Counter({r:3 for r in range(1,11)})
        histories={}
        for name,policy in (("champion",champion_standard(players)),
                            ("pull",H421Pull(players))):
            won,hist=play(original,policy,Random(seed+10000000),cards_per_turn=1,trace=True)
            assert (independent_replay(original,hist)>10)==won
            assert len(hist)<=ROUNDS[players] and (won or len(hist)==ROUNDS[players])
            assert all(tuple(s for s,_ in moves)==tuple(range(players))
                       for _before,moves,_after in hist)
            histories[name]=hist;flags[name][i]=int(won)
        old,new=histories["champion"],histories["pull"]
        assert old[:CUT[players]]==new[:CUT[players]]
        if old!=new:
            counts["changed_public_deals"]+=1
            witnesses.setdefault("first_pull_changed",seed)
        won=bool(flags["champion"][i])
        audit=forensic(players,original,old,won)
        if audit["early"]:
            feasible=post=won;one=False
        else:
            feasible=audit["feasible"];post=audit["post"]
            fs=audit["flips"]
            one=bool(not won and fs)
            counts["private_pull_opportunities"]+=audit["pull_opportunities"]
            counts["physically_recoverable_losses"]+=int(not won and feasible)
            if one:
                counts["one_seat_recoverable_losses"]+=1
                counts["winning_one_seat_flip_actions"]+=len(fs)
                nseats=len(set(f["seat"] for f in fs))
                counts["unique_pivotal_seat_cases"]+=int(nseats==1)
                counts["multiple_pivotal_seat_cases"]+=int(nseats>1)
                counts["last_target_flips"]+=sum(f["last_target"] for f in fs)
                counts["monopoly_flips"]+=sum(f["monopoly"] for f in fs)
                counts["time_forced_flips"]+=sum(f["time_forced"] for f in fs)
                for f in fs:
                    counts["pivots_seat_"+str(f["seat"])]+=1
                    counts["flips_to_lower"]+=int(f["to_rank"]<f["from_rank"])
                    counts["flips_to_higher"]+=int(f["to_rank"]>f["from_rank"])
                witnesses.setdefault("first_one_seat",dict(seed=seed,
                  target=audit["target"],incumbent=audit["incumbent"],flips=fs[:8]))
        flags["oracle"][i]=int(feasible)
        flags["post"][i]=int(post)
        flags["single"][i]=int(one)
        if (i+1)%50==0:print("H421_PROGRESS",players,start,i+1,flush=True)
    counts["games"]=games
    counts["champion_wins"]=sum(flags["champion"])
    counts["pull_wins"]=sum(flags["pull"])
    counts["oracle_before_cut"]=sum(flags["oracle"])
    counts["oracle_after_champion_penult"]=sum(flags["post"])
    assert counts["oracle_before_cut"]>=counts["oracle_after_champion_penult"]>=counts["champion_wins"]
    assert counts["one_seat_recoverable_losses"]==sum(flags["single"])
    out=dict(experiment="H421",players=players,start=start,games=games,
        all_original_deals_independently_replayed=True,
        counts=dict(counts),paired=compare(flags["pull"],flags["champion"]),
        flags_hex={k:bytes(v).hex() for k,v in flags.items()},
        first_witnesses=witnesses,
        caveat="Offline oracle inspects true physical hands, NEVER the playable policy; development only, no untouched holdouts.")
    print("H421_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.players,a.start,a.games)
