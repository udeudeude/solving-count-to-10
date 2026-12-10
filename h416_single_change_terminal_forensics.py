"""H416 independent OFFLINE physical forensic witness for sole H414 changed deal.

This code is *not* a playable policy: it deliberately accesses true original
hands only AFTER the game to determine whether a winning terminal schedule
exists. The live H414 code never imports it.
"""
import json
from itertools import product
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h216_five_portfolio import H216FivePortfolio
from h396_five_early_window import H396Five
from h398_five_shadow_insurance import H398ShadowFive
from h414_counterfactual_winning_support_five import (
    H414SupportFive, old_winning_support)
from h412_dominance_conversion_audit import tail_win

SEED=20405600074

def examine(seed=SEED):
    physical=deal(5,Random(seed))
    arms={"H216":H216FivePortfolio(),"H396":H396Five("bayes"),
          "H398":H398ShadowFive(),"H414":H414SupportFive()}
    runs={}
    for name,policy in arms.items():
        won,history=play(physical,policy,Random(seed+10000000),
                         trace=True,cards_per_turn=1)
        assert (independent_replay(physical,history)>10)==won
        runs[name]=(won,history)
    old=runs["H398"][1]
    new=runs["H414"][1]
    assert old[:4]==new[:4]
    assert old!=new and not any(w for w,h in runs.values()),(
        "this is a known source archived changed losing deal",seed)
    public=old[:4]
    remaining=[list(h) for h in physical]
    for _before,moves,_after in public:
        for seat,rank in moves:remaining[seat].remove(rank)
    assert all(len(h)==2 for h in remaining)
    c,f,mode=old_winning_support(public)
    current=tuple(v for s,v in old[4][1])
    altered=tuple(v for s,v in new[4][1])
    changed=tuple(s for s in range(5) if current[s]!=altered[s])
    candidates=list(product(*(sorted(set(h)) for h in remaining)))
    victories=[a for a in candidates if tail_win(5,public[3][2],remaining,a)]
    distance=lambda a,b:sum(x!=y for x,y in zip(a,b))
    report=dict(experiment="H416",original_seed=seed,
      FOR_FORENSIC_ONLY_true_terminal_hands=remaining,
      public_four_rows=public,
      cut_target=public[-1][2],
      h216_winning_support_worlds=f,mode=mode,
      support_sizes=None if c is None else [len(v) for v in c],
      changed_seats=changed,
      changed_pair_membership=[dict(seat=s,own_pair=tuple(sorted(remaining[s])),
                                    is_H216_winning_supported=(
                                         None if c is None
                                         else tuple(sorted(remaining[s])) in c[s]))
                               for s in changed],
      before_joint_action=current,
      after_joint_action=altered,
      genuine_joint_actions=len(candidates),
      omniscient_winning_joint_actions=len(victories),
      closest_winning_to_H398=(
         None if not victories else min(distance(current,a) for a in victories)),
      closest_winning_to_H414=(
         None if not victories else min(distance(altered,a) for a in victories)),
      first_three_omniscient_winning_actions=victories[:3],
      winners={name:won for name,(won,h) in runs.items()},
      caveat="H416 uses original hidden hands OFFLINE ONLY for forensic math. This is not an allowed live game strategy.")
    print("H416_COMPLETE "+json.dumps(report,sort_keys=True))
    return report

if __name__=="__main__":
    examine()
