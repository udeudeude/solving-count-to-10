"""H537: exploratory complete-game STANDARD 4/5/6 second-row cascade sampler.

The live algorithm sees own remaining cards, public attributable cards, target,
and seat; samples hypothetical opponents, NEVER the actual opponent hands.
Its surrogate is not a correctly champion-policy-conditioned posterior.
"""
import argparse
import hashlib
import json
from collections import Counter
from math import comb
from random import Random
from game import deal, play
from standard_champions import champion_standard

MODES = ("champion", "suffix_control", "cascade", "insurance", "insurance_strict")
STARTS = {4:(20411640000,20411641000),
          5:(20411650000,20411651000),
          6:(20411660000,20411661000)}
METRICS = ("win","second_advance","second_advance_three",
           "fatal_by_second","fatal_ever")

def sizes(n):
    return (8,8,7,7) if n==4 else (6,)*5 if n==5 else (5,)*6

def progress(target,moves):
    counts=Counter(v for _s,v in moves)
    while target<=10 and counts[target]==1:
        target+=1
    return target

def public_spent(history):
    counts=Counter()
    for _before,moves,_after in history:
        counts.update(v for _seat,v in moves)
    return counts

def hypothetical_opponents(hand,target,history,seat,n,worlds=32):
    """Own-hand/public-only legal physical allocations; NOT true posterior."""
    if n not in STARTS or not 0<=seat<n or worlds<1 or not history:
        raise ValueError("invalid sampler parameters")
    spent=public_spent(history)
    available=Counter({v:3 for v in range(1,11)})
    available.subtract(spent)
    available.subtract(Counter(hand))
    if any(available[v]<0 for v in range(1,11)):
        raise ValueError("illegal public/own-card partition")
    deck=[v for v in range(1,11) for _ in range(available[v])]
    capacity=[size-len(history) for size in sizes(n)]
    if len(hand)!=capacity[seat]:
        raise ValueError("invalid own hand length")
    others=[s for s in range(n) if s!=seat]
    if len(deck)!=sum(capacity[s] for s in others):
        raise ValueError("unseen physical card count mismatch")
    public_input=repr((n,seat,target,tuple(sorted(hand)),history)).encode()
    rng=Random(int.from_bytes(
        hashlib.blake2b(public_input,digest_size=8).digest(),"big"))
    for _ in range(worlds):
        rng.shuffle(deck)
        cursor=0
        proposed=[]
        for other_seat in others:
            count=capacity[other_seat]
            cards=deck[cursor:cursor+count]
            cursor+=count
            freq=Counter(cards)
            choices=sorted(freq)
            weights=[]
            for value in choices:
                gap=value-target
                priority=({0:8.,1:5.,2:3.,3:2.}.get(gap,1.)
                          if gap>=0 else 1.25)
                weights.append(priority*(1.+0.2*(freq[value]-1)))
            proposed.append((other_seat,rng.choices(choices,weights=weights)[0]))
        assert cursor==len(deck)
        yield tuple(proposed)

def expected_window(hand,target,history,seat,n,options,mode,worlds=32):
    """Coupled opponent simulations score a contiguous chain, not rank-1 alone."""
    if mode not in ("cascade","insurance","insurance_strict"):
        raise ValueError("invalid scoring mode")
    spent=public_spent(history)
    scores={v:0. for v in options}
    if any(spent[r]==3 for r in range(target,11)):
        return scores
    for others in hypothetical_opponents(hand,target,history,seat,n,worlds):
        for selected in options:
            shown=others+((seat,selected),)
            after=progress(target,shown)
            used=spent+Counter(v for _s,v in shown)
            newly_dead=sum(used[r]==3 and spent[r]<3
                           for r in range(after,11))
            score=float(after-target)
            if mode!="cascade":
                score-=2.5*newly_dead
            if mode=="insurance_strict" and selected>after:
                score-=0.45/hand.count(selected)
            scores[selected]+=score
    return {v:score/worlds for v,score in scores.items()}

class H537Window:
    def __init__(self,n,mode):
        if n not in STARTS or mode not in MODES:
            raise ValueError("STANDARD 4/5/6 and frozen modes only")
        self.n=n
        self.mode=mode
        self.base=champion_standard(n)
        self.changed=0
    def __call__(self,hand,target,history,seat,rng):
        # A changed second row is outside the incumbent Bayesian suffix prior.
        # Use a consistent playable continuation in both the candidate and
        # a matched suffix_control arm, never silently swallow that assertion.
        if self.mode!="champion" and len(history)>=2:
            return min((v for v in hand if v>=target),default=min(hand))
        proposed=self.base(hand,target,history,seat,rng)
        if not isinstance(proposed,int) or proposed not in hand:
            raise AssertionError("champion card illegal")
        if (self.mode in ("champion","suffix_control") or len(history)!=1
                or seat!=(target+len(history))%self.n or target>10):
            return proposed
        if any(public_spent(history)[r]==3 for r in range(target,11)):
            return proposed
        options=sorted({proposed}|{v for v in hand
                                  if target-1<=v<=target+3})
        if len(options)==1:
            return proposed
        scores=expected_window(hand,target,history,seat,self.n,
                               options,self.mode)
        margin=1.10 if self.mode=="insurance_strict" else 0.65
        best=max(options,key=lambda v:(scores[v],int(v==proposed),-v))
        if best!=proposed and scores[best]>scores[proposed]+margin:
            self.changed+=1
            return best
        return proposed

def independent_replay(original,history,n):
    """Physical rank-count audit independent of the production game resolver."""
    remaining=[Counter(h) for h in original]
    spent=Counter()
    target=1
    death=None
    limit=7 if n==4 else 30//n
    for step,(before,moves,after) in enumerate(history,1):
        assert step<=limit and before==target
        assert tuple(seat for seat,_ in moves)==tuple(range(n))
        observed=Counter()
        for seat,value in moves:
            assert 1<=value<=10 and remaining[seat][value]>0
            remaining[seat][value]-=1
            spent[value]+=1
            observed[value]+=1
        while target<=10 and observed[target]==1:
            target+=1
        assert after==target
        if death is None and any(spent[r]==3 for r in range(target,11)):
            death=step
    assert target>10 or len(history)==limit
    expected=(tuple(z-len(history) for z in sizes(n))
              if target>10 else ((1,1,0,0) if n==4 else (0,)*n))
    assert tuple(sum(c.values()) for c in remaining)==expected
    return target>10,death

def exact_p(a,b):
    n=a+b
    return min(1.,2*sum(comb(n,k) for k in range(min(a,b)+1))/2**n) if n else 1.

def trial(n,start,games=300):
    if n not in STARTS or start not in STARTS[n] or not 2<=games<=300:
        raise ValueError("only frozen matched development cohorts")
    flags={m:{k:bytearray(games) for k in METRICS} for m in MODES}
    changed=Counter()
    examples={}
    for i in range(games):
        seed=start+i
        original=deal(n,Random(seed))
        assert tuple(map(len,original))==sizes(n)
        assert Counter(v for h in original for v in h)==Counter({
            r:3 for r in range(1,11)})
        records={}
        for mode in MODES:
            agent=H537Window(n,mode)
            winner,history=play(original,agent,Random(seed+10000000),
                                trace=True,cards_per_turn=1)
            verified,death=independent_replay(original,history,n)
            assert verified==winner
            b,a=(history[1][0],history[1][2]) if len(history)>1 else (
                history[0][2],history[0][2])
            measures={"win":int(winner),"second_advance":int(a>b),
                      "second_advance_three":int(a>=b+3),
                      "fatal_by_second":int(death is not None and death<=2),
                      "fatal_ever":int(death is not None)}
            for metric in METRICS:
                flags[mode][metric][i]=measures[metric]
            changed[mode]+=agent.changed
            records[mode]=(history,measures,death)
            if mode!="champion":
                assert history[0]==records["champion"][0][0],(
                    "opening changed",seed,mode)
        for mode in MODES[1:]:
            before=records["champion"]
            after=records[mode]
            if before[1]["win"]!=after[1]["win"]:
                label=mode+("_rescue" if after[1]["win"] else "_regression")
                examples.setdefault(label,{"seed":seed,"champion":before[0],
                    "challenger":after[0],
                    "champion_fatal_round":before[2],
                    "challenger_fatal_round":after[2]})
        if (i+1)%50==0:
            print("H537_PROGRESS",n,start,i+1,flush=True)
    totals={m:{k:sum(data) for k,data in d.items()}
            for m,d in flags.items()}
    paired={}
    paired_vs_suffix={}
    for mode in MODES[1:]:
        paired[mode]={}
        for metric in METRICS:
            baseline,candidate=flags["champion"][metric],flags[mode][metric]
            rescued=sum(x==0 and y==1 for x,y in zip(baseline,candidate))
            regressed=sum(x==1 and y==0 for x,y in zip(baseline,candidate))
            assert rescued-regressed==totals[mode][metric]-totals["champion"][metric]
            paired[mode][metric]={"rescues":rescued,"regressions":regressed,
                                  "two_sided_p":exact_p(rescued,regressed)}
    for mode in ("cascade","insurance","insurance_strict"):
        paired_vs_suffix[mode]={}
        for metric in METRICS:
            a,b=flags["suffix_control"][metric],flags[mode][metric]
            rescued=sum(x==0 and y==1 for x,y in zip(a,b))
            regressed=sum(x==1 and y==0 for x,y in zip(a,b))
            assert rescued-regressed==totals[mode][metric]-totals["suffix_control"][metric]
            paired_vs_suffix[mode][metric]={
                "rescues":rescued,"regressions":regressed,
                "two_sided_p":exact_p(rescued,regressed)}
    result={"experiment":"H537","players":n,"start":start,"games":games,
            "original_30_card_deck":True,"full_game":True,
            "first_row_identical":True,"only_one_second_row_intervener":True,
            "approximate_posterior_not_qualified":True,
            "same_late_suffix_control":True,"holdouts_used":False,
            "totals":totals,"paired":paired,
            "paired_vs_same_suffix_control":paired_vs_suffix,
            "changed_cards":dict(changed),
            "examples":examples,
            "flags_hex":{m:{k:bytes(data).hex() for k,data in d.items()}
                         for m,d in flags.items()}}
    print("H537_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--players",type=int,required=True,choices=(4,5,6))
    cli.add_argument("--start",type=int,required=True)
    cli.add_argument("--games",type=int,default=300)
    args=cli.parse_args()
    trial(args.players,args.start,args.games)
