"""H581 finite single-hand 2-reservation interval theorem and adversarial search."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
from random import Random
from h580_rank_window_certificate import find_cap3_representatives
from h579_balanced_backbone import deal


def hand_good_pairs(hand):
    count=Counter(hand)
    out=[]
    for a,b in combinations(sorted(count),2):
        after=count.copy();after[a]-=1;after[b]-=1
        if all(sum(after[r] for r in range(t,t+3))<=3 for t in range(1,9)):
            out.append((a,b))
    return out


def exhaustive_hand_profiles():
    outcomes=Counter();bad=[]
    for hand in combinations_with_replacement(range(1,11),6):
        if max(Counter(hand).values())>3:continue
        gross=max(sum(Counter(hand)[r] for r in range(t,t+3)) for t in range(1,9))==6
        options=hand_good_pairs(hand)
        outcomes[(gross,len(options))]+=1
        if not gross and not options:bad.append(hand)
    assert not bad
    return outcomes


def random_stress(restarts=15,steps=1500,seed=581012):
    rng=Random(seed);bad=[];tightest=(999,None);nchecks=0
    for restart in range(restarts):
        hands=[list(h) for h in deal(5,rng.randrange(1000000000))]
        def stats(hh):
            o=[hand_good_pairs(x) for x in hh]
            if any(not x for x in o):return None
            return (sum(len(x) for x in o),max(len(x) for x in o))
        st=stats(hands)
        if st is None:continue
        for j in range(steps):
            a,b=rng.sample(range(5),2);i=rng.randrange(6);k=rng.randrange(6)
            hands[a][i],hands[b][k]=hands[b][k],hands[a][i]
            q=stats(hands)
            score=(1000 if q is None else q[0])
            old=(1000 if st is None else st[0])
            if q is None or (score>old and rng.random()>0.005):
                hands[a][i],hands[b][k]=hands[b][k],hands[a][i]
                continue
            st=q;nchecks+=1
            if st[0]<tightest[0]:tightest=(st[0],(tuple(tuple(h) for h in hands),st))
            if find_cap3_representatives(hands) is None:
                bad.append(tuple(tuple(h) for h in hands));break
        if bad:break
    return {'restarts':restarts,'steps':steps,'accepted_no_gross':nchecks,
            'lowest_total_feasible_pairs':tightest[0],
            'worst_found':tightest[1], 'nongross_counterexamples':bad}


if __name__=='__main__':
    print('single hand',exhaustive_hand_profiles())
    print('stress',random_stress())
