"""H538: conditional off-support fallback for H537 rotating cascade interventions.

Prospectively frozen NEW original STANDARD 4/5/6 cohorts. Do not silently ask
champion Bayes planners to decide off the support of their original codebook.
A corrected prior would be needed before any championship promotion.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal,play
from standard_champions import champion_standard
from h537_cascade_window import (sizes,public_spent,expected_window,
                                   independent_replay,exact_p)

MODES=("champion","patched_sham","cascade","insurance","insurance_strict")
STARTS={4:(20411840000,20411841000),
        5:(20411850000,20411851000),
        6:(20411860000,20411861000)}
METRICS=("win","second_advance","fatal_by_second","fatal_ever")

def supported_error(exc):
    msg=str(exc)
    return any(fragment in msg for fragment in (
        "original physical prior missing own pair",
        "incorrect original-deal-conditioned own support",
        "real own hand missing from coherent posterior",
        "H396 empty true-prior seat support",
        "H384 exact public posterior has empty seat support",
        "no locally compatible six-seat pairs",
        "no original physical H384 deal compatible",
        "H396 actual public incompatible with all original decks"))

class H538OffSupport:
    def __init__(self,n,mode):
        if n not in STARTS or mode not in MODES:
            raise ValueError("invalid frozen STANDARD protocol")
        self.n=n
        self.mode=mode
        self.base=champion_standard(n)
        self.changes=0
        self.fallbacks=0
        self.missing_examples=[]
    def __call__(self,hand,target,history,seat,rng):
        try:
            proposed=self.base(hand,target,history,seat,rng)
        except AssertionError as exc:
            # The H384/H398/H196 original champion's conditional support was
            # computed for its own unmodified earlier policy. This exception
            # is expected only after OUR second-row intervention.
            if (self.mode=="champion" or self.mode=="patched_sham"
                    or len(history)<2 or not supported_error(exc)):
                raise
            self.fallbacks+=1
            if len(self.missing_examples)<3:
                self.missing_examples.append((len(history),seat,tuple(hand),
                                               target,str(exc)[:150]))
            # Legal public/private-only fallback; its posterior is approximate.
            options=sorted(set(hand))
            if public_spent(history)[target]>=2 and target in hand:
                return target  # certified last publicly surviving rank
            if any(public_spent(history)[r]>=3 for r in range(target,11)):
                return min((v for v in hand if v>=target),default=min(hand))
            scores=expected_window(hand,target,history,seat,self.n,
                                   options,"insurance",worlds=32)
            return max(options,key=lambda v:(scores[v],-v))
        if not isinstance(proposed,int) or proposed not in hand:
            raise AssertionError("underlying source did not select an own card")
        if (self.mode in ("champion","patched_sham") or len(history)!=1
                or seat!=(target+len(history))%self.n):
            return proposed
        spent=public_spent(history)
        if any(spent[r]>=3 for r in range(target,11)):
            return proposed
        options=sorted({proposed}|{v for v in hand
                                  if target-1<=v<=target+3})
        if len(options)<=1:
            return proposed
        scores=expected_window(hand,target,history,seat,self.n,
                               options,self.mode,worlds=32)
        margin=1.10 if self.mode=="insurance_strict" else 0.65
        best=max(options,key=lambda v:(scores[v],int(v==proposed),-v))
        if best!=proposed and scores[best]>scores[proposed]+margin:
            self.changes+=1
            return best
        return proposed

def trial(n,start,games=300):
    if n not in STARTS or start not in STARTS[n] or not 2<=games<=300:
        raise ValueError("only frozen fresh development cohorts")
    flags={m:{k:bytearray(games) for k in METRICS} for m in MODES}
    changed=Counter()
    fallbacks=Counter()
    fallback_examples={}
    examples={}
    for i in range(games):
        seed=start+i
        original=deal(n,Random(seed))
        assert tuple(map(len,original))==sizes(n)
        assert Counter(v for hand in original for v in hand)==Counter({
            r:3 for r in range(1,11)})
        histories={}
        for mode in MODES:
            policy=H538OffSupport(n,mode)
            won,history=play(original,policy,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            second,dead=independent_replay(original,history,n)
            assert won==second
            b,a=(history[1][0],history[1][2]) if len(history)>1 else (
                history[0][2],history[0][2])
            metrics={"win":int(won),"second_advance":int(a>b),
                     "fatal_by_second":int(dead is not None and dead<=2),
                     "fatal_ever":int(dead is not None)}
            for key in METRICS:
                flags[mode][key][i]=metrics[key]
            changed[mode]+=policy.changes
            fallbacks[mode]+=policy.fallbacks
            if policy.missing_examples:
                fallback_examples.setdefault(mode,{"seed":seed,
                    "off_support":policy.missing_examples})
            histories[mode]=(history,metrics,dead)
            assert history[0]==histories["champion"][0][0]
            if mode=="patched_sham":
                assert history==histories["champion"][0]
                assert policy.fallbacks==0
        for mode in MODES[2:]:
            control,candidate=histories["champion"],histories[mode]
            if control[1]["win"]!=candidate[1]["win"]:
                tag=mode+("_rescue" if candidate[1]["win"] else "_regression")
                examples.setdefault(tag,{"seed":seed,"champion":control[0],
                    "challenger":candidate[0],"champion_death":control[2],
                    "challenger_death":candidate[2]})
        if (i+1)%50==0:
            print("H538_PROGRESS",n,start,i+1,flush=True)
    totals={m:{k:sum(data) for k,data in metrics.items()}
            for m,metrics in flags.items()}
    paired={}
    for mode in MODES[2:]:
        paired[mode]={}
        for metric in METRICS:
            base,new=flags["champion"][metric],flags[mode][metric]
            a=sum(x==0 and y==1 for x,y in zip(base,new))
            b=sum(x==1 and y==0 for x,y in zip(base,new))
            assert a-b==totals[mode][metric]-totals["champion"][metric]
            paired[mode][metric]={"rescues":a,"regressions":b,
                                  "two_sided_p":exact_p(a,b)}
    result={"experiment":"H538","players":n,"start":start,"games":games,
        "original_30_card_deck":True,"full_game":True,
        "no_untouched_holdouts":True,"first_round_identical":True,
        "patched_sham_identical_to_champion":True,
        "policy_conditioned_posterior_not_repaired":True,
        "metrics":totals,"paired":paired,
        "changed_cards":dict(changed),"off_support_fallbacks":dict(fallbacks),
        "fallback_examples":fallback_examples,"examples":examples,
        "flags_hex":{m:{key:bytes(data).hex() for key,data in metrics.items()}
                     for m,metrics in flags.items()}}
    print("H538_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--players",type=int,required=True,choices=(4,5,6))
    cli.add_argument("--start",type=int,required=True)
    cli.add_argument("--games",type=int,default=300)
    args=cli.parse_args()
    trial(args.players,args.start,args.games)
