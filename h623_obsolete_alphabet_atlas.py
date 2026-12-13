"""H623: exact obsolete-card alphabet and untouched original-standard census.

Observational auditor: all opponent hands are inspected ONLY after legal
champion plays. This is NOT a new protocol or an altered-policy win trial.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

CAP = {4: 7, 5: 6, 6: 5}
BLOCKS = {n: (20623000000+1000000*n, 20623100000+1000000*n)
          for n in CAP}
GAMES = 150


def choose(n,k):
    return comb(n,k) if n>=0 and 0<=k<=n else 0


def exact_capacity(m,t):
    """Original 30 DISTINCT physical cards, uniformly chosen m-card hand.

    Inclusion-exclusion for >=2 DISTINCT obsolete ranks, a=t-1.
    Target intersection subtracts count excluding the three target cards.
    NOT a posterior conditioned on playing a champion policy.
    """
    if not (0<=m<=30 and 1<=t<=10):
        raise ValueError("original-deck hand size and target required")
    a=t-1
    def total(N):
        if a<2:
            return 0
        return (choose(N,m)-a*choose(N-3*(a-1),m)
                +(a-1)*choose(N-3*a,m))
    denom=choose(30,m)
    abundant=total(30)
    abundant_with_target=abundant-total(27)
    target_hands=denom-choose(27,m)
    assert 0<=abundant_with_target<=min(abundant,target_hands)
    assert abundant<=denom
    return dict(hand_size=m,target=t,denominator=denom,
                two_obsolete=abundant,
                target_and_two_obsolete=abundant_with_target,
                target_hands=target_hands,
                pct=round(100*abundant/denom,6),
                pct_among_target_holders=(
                    round(100*abundant_with_target/target_hands,6)
                    if target_hands else None))


def count_target(before, row):
    counts=Counter(v for _seat,v in row)
    target=before
    while target<=10 and counts[target]==1:
        target+=1
    return target


def audit_game(n,seed):
    hands=deal(n,Random(seed))
    assert tuple(map(len,hands)) == ((8,8,7,7) if n==4
                                     else (30//n,)*n)
    assert Counter(v for h in hands for v in h)==Counter(
        {v:3 for v in range(1,11)})
    won,history=play(hands,champion_standard(n),Random(seed+10000000),
                     cards_per_turn=1,trace=True)
    assert (independent_replay(hands,history)>10)==won
    assert len(history)<=CAP[n] and (won or len(history)==CAP[n])
    rem=[list(h) for h in hands]
    sites=target_sites=0
    alphabet=Counter()
    examples=[]
    for r,(before,row,after) in enumerate(history):
        assert tuple(s for s,_v in row)==tuple(range(n))
        assert count_target(before,row)==after
        for seat,value in row:
            hand=rem[seat]
            assert value in hand
            if r<CAP[n]-2 and before>=3 and value<before:
                obsolete=sorted(set(v for v in hand if v<before))
                if len(obsolete)>=2:
                    alternative=next(v for v in obsolete if v!=value)
                    changed=tuple((s,alternative if s==seat else v)
                                  for s,v in row)
                    assert count_target(before,changed)==after
                    assert value<before and alternative<before
                    # Both choices preserve every currently or subsequently
                    # needed physical rank, not merely the immediate count.
                    baseline_left=Counter(hand)
                    alternate_left=Counter(hand)
                    baseline_left[value]-=1
                    alternate_left[alternative]-=1
                    assert all(baseline_left[v]==alternate_left[v]
                               for v in range(before,11))
                    sites+=1
                    target_sites+=int(before in hand)
                    alphabet[len(obsolete)]+=1
                    if len(examples)<2:
                        examples.append(dict(round=r+1,seat=seat,
                             target=before,baseline=value,
                             alternative=alternative,obsolete=obsolete,
                             actor_holds_target=before in hand))
            hand.remove(value)
    if not won and n==4:
        assert tuple(map(len,rem))==(1,1,0,0)
    assert sum(map(len,rem))==30-sum(len(r[1]) for r in history)
    return dict(won=bool(won),sites=sites,target_sites=target_sites,
                alphabet=dict(alphabet),examples=examples)


def cohort(n,start):
    if n not in CAP or start not in BLOCKS[n]:
        raise ValueError("registered original FOUR/FIVE/SIX only")
    total=Counter()
    alphabet=Counter()
    flags={key:bytearray() for key in ("win","site","target_site")}
    examples={}
    for k in range(GAMES):
        seed=start+k
        x=audit_game(n,seed)
        win=x["won"]
        site=x["sites"]>0
        target_site=x["target_sites"]>0
        total["games"]+=1
        total["wins"]+=int(win)
        total["losses"]+=int(not win)
        total["sites"]+=x["sites"]
        total["target_sites"]+=x["target_sites"]
        total["games_with_site"]+=int(site)
        total["games_with_target_site"]+=int(target_site)
        total["losing_games_with_site"]+=int(site and not win)
        total["losing_games_with_target_site"]+=int(target_site and not win)
        alphabet.update(x["alphabet"])
        for key,value in zip(flags,(win,site,target_site)):
            flags[key].append(int(value))
        if site:
            examples.setdefault("site",dict(seed=seed,first=x["examples"][0]))
        if site and not win:
            examples.setdefault("losing_site",dict(seed=seed,first=x["examples"][0]))
        if (k+1)%50==0:
            print("H623_PROGRESS",n,start,k+1,flush=True)
    result=dict(players=n,start=start,games=GAMES,
                totals=dict(total),alphabet_sizes=dict(alphabet),
                flags_hex={key:bytes(v).hex() for key,v in flags.items()},
                examples=examples,complete_physical_replay=True)
    print("H623_COHORT "+json.dumps(result,sort_keys=True),flush=True)
    return result


def study(players):
    prior={str(n):{str(m):[exact_capacity(m,t) for t in (3,5,7,9)]
                   for m in ((8,7) if n==4 else (30//n,))}
           for n in players}
    blocks=[cohort(n,start) for n in players for start in BLOCKS[n]]
    result=dict(experiment="H623",prior=prior,blocks=blocks,
                scope="Exact unconditioned initial-hand combinatorics and fresh original observational champion histories; NOT a strategy improvement",
                no_championship_holdouts=True)
    print("H623_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),
                        nargs="+",default=[4,5,6])
    study(parser.parse_args().players)
