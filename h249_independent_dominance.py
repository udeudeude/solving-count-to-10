"""H249 independent bounded-card exhaustive skeptic: NO imports of H247/H249."""
from collections import Counter
from itertools import combinations_with_replacement

def inspect():
    total=pulse_cost=paired_cost=strict=positive=0
    for size in (4,5,6,7):
        for hand in combinations_with_replacement(range(1,11),size):
            multiplicities=Counter(hand)
            if (multiplicities[1]>2 or multiplicities[2]>2
                    or any(multiplicities[k]>3 for k in range(3,11))):
                continue
            for target in range(3,11):
                fact=int(target in hand)
                for baseline in set(hand):
                    if fact and 1 in hand:
                        pulse=1
                    elif baseline!=1:
                        pulse=baseline
                    else:
                        alternatives=sorted(v for v in set(hand) if v!=1)
                        obsolete=[v for v in alternatives if v<target]
                        pulse=obsolete[0] if obsolete else alternatives[0]
                    if 1 in hand and 2 in hand:
                        pair=2 if fact else 1
                    elif baseline>=3:
                        pair=baseline
                    else:
                        pair=min(v for v in hand if v>=3)
                    assert pulse in hand and pair in hand
                    assert (pulse==1)==bool(fact and 1 in hand)
                    a=int(baseline<target<=pulse)
                    b=int(baseline<target<=pair)
                    assert a<=b,(hand,target,baseline,pulse,pair)
                    total+=1; pulse_cost+=a; paired_cost+=b
                    strict+=int(a<b);positive+=int(pulse==1)
    result=dict(cases=total,pulse_forced=pulse_cost,
                paired_forced=paired_cost,strict_advantages=strict,
                authenticated_pulse_cases=positive,counterexamples=0)
    assert result==dict(cases=522352,pulse_forced=4194,
                        paired_forced=15996,strict_advantages=11802,
                        authenticated_pulse_cases=96912,counterexamples=0),result
    return result

if __name__=="__main__":
    import json
    print("H249_EXACT_DOMINANCE "+json.dumps(inspect(),sort_keys=True))
