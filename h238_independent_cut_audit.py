"""H238 independent standalone physical-cut audit (no project-game imports).

This does NOT estimate full-game success: target t is set to a seat's higher
residual card at a random physical original-deck two-round cut. It exhaustively
enumerates every other seat's penultimate choice, conditionally on H238's
theorem certificate, checking NO old-win/new-loss counterexamples.
"""
import argparse
from collections import Counter
from itertools import product
from random import Random


def independent_progress(t, cards):
    counts=Counter(cards)
    while t<=10 and counts[t]==1:
        t+=1
    return t


def independent_outcome(t, hands, chosen):
    if any(card not in hand for card,hand in zip(chosen,hands)):
        raise AssertionError("nonphysical move")
    nxt=independent_progress(t,chosen)
    if nxt>10:
        return True
    final=[]
    for hand,card in zip(hands,chosen):
        others=list(hand)
        others.remove(card)
        final.extend(others)
    return independent_progress(nxt,final)>10


def independent_audit(sample=15000):
    if not 1<=sample<=100000:
        raise ValueError("registered sample must be 1..100000")
    results={}
    for players in (4,5,6):
        rng=Random(173000000+players)
        audited=states=rescues=0
        first=None
        for _ in range(sample):
            deck=[v for v in range(1,11) for _ in range(3)]
            rng.shuffle(deck)
            physical=[deck[i::players] for i in range(players)]
            if Counter(x for h in physical for x in h) != Counter(
                    {v:3 for v in range(1,11)}):
                raise AssertionError("bad physical 30-card deck")
            # Original FOUR turns 7/8 leave its final two seats active;
            # FIVE/SIX all active seats have two final-round cards.
            residual=[tuple(h[-(2 if players!=4 or s<2 else 1):])
                      for s,h in enumerate(physical)]
            for seat,hand in enumerate(residual):
                if len(hand)!=2 or len(set(hand))!=2:
                    continue
                t,obsolete=max(hand),min(hand)
                if sum(v==t for h in residual for v in h)!=1:
                    continue
                states+=1
                choices=[sorted(set(h)) if j!=seat else (obsolete,)
                         for j,h in enumerate(residual)]
                for trial in product(*choices):
                    changed=list(trial)
                    changed[seat]=t
                    old=independent_outcome(t,residual,trial)
                    new=independent_outcome(t,residual,tuple(changed))
                    if old and not new:
                        raise AssertionError(("H238 theorem counterexample",
                                              players,seat,t,residual,trial))
                    audited+=1
                    if new and not old:
                        rescues+=1
                        if first is None:
                            first=(t,tuple(residual),seat,trial)
        results[players]=(states,audited,rescues,first)
        print("H238_INDEPENDENT",players,"physical_cut_states",states,
              "enumerated_other_choices",audited,"regressions",0,
              "strict_rescue_cases",rescues,"first_witness",first,flush=True)
    return results


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--sample",type=int,default=15000)
    x=p.parse_args()
    independent_audit(x.sample)
