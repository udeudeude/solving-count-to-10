"""H225 SIX: public-posterior team coordinate ascent in interleaved seat orders.

The opening and original 30-card Bayesian prior are IDENTICAL to frozen H196.
Only the public deterministic endgame codebook candidate search is enlarged:
forward/reverse, then even-odd and outside-in. Every seat knows the public
history and chooses only from its own actual two-card hand. No hidden-hand leak.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from exact_public_team_six import exact_public_team_plan_six
from h196_bidirectional_six import H196BidirectionalSix
from h202_zero_claim_rescue_standard import paired_p
from standard_champions import pre_h191_standard

SEEDS=(1561600000,1562600000)
DEVELOPMENT_COUNT=400


@dataclass(frozen=True)
class H225InterleavedSix:
    """Four public deterministic coordinate orders; H196 otherwise unchanged."""
    def __call__(self,hand,target,history,seat,rng):
        if len(history)!=3 or len(hand)!=2:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        table,mass,stats=exact_public_team_plan_six(
            tuple(history),10000,2,"best_four","h116","initial","portfolio")
        if not table:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in table[seat]:
            raise AssertionError(("H225 physically possible own hand excluded",seat,own))
        pick=table[seat][own]
        if pick not in hand:
            raise AssertionError("H225 selected absent card")
        return pick


def cohort(start,count=DEVELOPMENT_COUNT,audit=10):
    if start not in SEEDS or not 2<=count<=DEVELOPMENT_COUNT or not 0<=audit<=count:
        raise ValueError("frozen SIX developmental blocks only")
    policies={"H196":H196BidirectionalSix(),"H225":H225InterleavedSix()}
    results={name:bytearray(count) for name in policies}
    stats=Counter()
    witnesses={}
    gain_sum=0.0
    for i in range(count):
        seed=start+i
        physical=deal(6,Random(seed))
        assert tuple(map(len,physical))==(5,)*6
        traces={}
        for name,policy in policies.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                            trace=True,cards_per_turn=1)
            results[name][i]=int(won)
            traces[name]=trace
            if (independent_replay(physical,trace)>10)!=won:
                raise AssertionError(("independent physical replay disagrees",seed,name))
            for _before,moves,_after in trace:
                if tuple(p for p,_v in moves)!=tuple(range(6)):
                    raise AssertionError(("nonattributable SIX one-card play",seed,name))
        assert traces["H225"][:3]==traces["H196"][:3],seed
        if results["H225"][i] and not results["H196"][i]:
            witnesses.setdefault("rescued",seed)
        if results["H196"][i] and not results["H225"][i]:
            witnesses.setdefault("regressed",seed)
        if len(traces["H196"])>3:
            public=traces["H196"][:3]
            old,omass,ostats=exact_public_team_plan_six(
                public,10000,2,"best","h116","initial","portfolio")
            new,nmass,nstats=exact_public_team_plan_six(
                public,10000,2,"best_four","h116","initial","portfolio")
            if bool(old)!=bool(new) or omass!=nmass or ostats[0]!=nstats[0]:
                raise AssertionError(("expanded search changed support",seed))
            if new:
                stats["eligible"]+=1
                if not 0<omass or not nstats[2]>=ostats[2]:
                    raise AssertionError(("conditional theoretical dominance failed",seed))
                if nstats[2]>ostats[2]:
                    stats["strict_gain_prefix"]+=1
                    witnesses.setdefault("strict_expected_gain",seed)
                gain_sum+=(nstats[2]-ostats[2])/nmass
                if i<audit:
                    residual=[list(h) for h in physical]
                    for _before,moves,_after in public:
                        for seat,card in moves:residual[seat].remove(card)
                    for seat,hand in enumerate(residual):
                        own=tuple(sorted(hand))
                        assert own in old[seat] and own in new[seat]
                        assert dict(traces["H225"][3][1])[seat]==new[seat][own]
            else:
                stats["capped_or_extinct"]+=1
        if traces["H196"]!=traces["H225"]:
            stats["different_terminal_trace"]+=1
        if (i+1)%50==0:
            print("H225_PROGRESS",start,i+1,
                  {k:sum(v) for k,v in results.items()},flush=True)
    rescues=sum(int(a and not b) for a,b in zip(results["H225"],results["H196"]))
    losses=sum(int(b and not a) for a,b in zip(results["H225"],results["H196"]))
    print("H225_COMPLETE",start,count,
          "actual_wins",{k:sum(v) for k,v in results.items()},
          "paired_rescues",rescues,"regressions",losses,
          "delta_pp",100*(rescues-losses)/count,
          "exploratory_p",paired_p(rescues,losses),
          "diagnostics",dict(stats),
          "sum_conditional_exact_gain_pp",round(100*gain_sum,6),
          "witnesses",witnesses,flush=True)
    return results


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=SEEDS)
    p.add_argument("count",nargs="?",type=int,default=DEVELOPMENT_COUNT)
    p.add_argument("--audit",type=int,default=10)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
