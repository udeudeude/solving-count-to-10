"""FIVE STANDARD: a public meta-choice between two exact team-plan basins.

H91: constructing BOTH shield-initialized and ConditionedFifth-initialized
all-seat coordinate-ascent public contingency maps, then selecting whichever
has the higher exact common-posterior expected-wins numerator, should weakly
dominate EACH of those two complete terminal policies in conditional Bayesian
expectation. It need not dominate deal-by-deal or beat the confirmed champion
on a finite sample. The actual hidden deal is never supplied to this choice.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from policy_conditioned_posterior import actual_shield, ConditionedFifth
from public_team_five import PublicTeamFive, public_team_plan_five
from last_copy_shield_standard import paired


@lru_cache(maxsize=128)
def public_seed_ensemble_plan_five(history):
    """Return (tables, mass, score, selected_start, advantage_numerator)."""
    public = tuple(history)
    shield = public_team_plan_five(public, "best", 3, "shield")
    conditioned = public_team_plan_five(public, "best", 3, "conditioned")
    if shield[1] != conditioned[1]:
        raise AssertionError(("different physical posterior mass",
                              shield[1],conditioned[1]))
    mass = shield[1]
    if mass == 0:
        assert not shield[0] and not conditioned[0]
        return (), 0, 0, "abstain", 0
    sh_score = shield[2][1]
    co_score = conditioned[2][1]
    if not 0 <= sh_score <= mass or not 0 <= co_score <= mass:
        raise AssertionError(("invalid posterior team utility",sh_score,co_score,mass))
    if co_score > sh_score:
        return conditioned[0],mass,co_score,"conditioned",co_score-sh_score
    return shield[0],mass,sh_score,"shield",0


@dataclass(frozen=True)
class PublicSeedEnsembleFive:
    def __call__(self, hand, target, history, player, rng):
        old=actual_shield(5)(hand,target,history,player,rng)
        if len(history)!=4 or len(hand)!=2:
            return old
        tables,mass,score,selected,advantage=public_seed_ensemble_plan_five(tuple(history))
        if not tables:
            assert mass==0
            return old
        private=tuple(sorted(hand))
        if private not in tables[player]:
            raise AssertionError(("true private type excluded",player,private))
        action=tables[player][private]
        if action not in hand:
            raise AssertionError(("illegal ensemble action",player,private,action))
        return action


def cohort(start,count,audit=30):
    base=actual_shield(5)
    incumbent=ConditionedFifth(base)
    champion=PublicTeamFive("best",3,"shield")
    ensemble=PublicSeedEnsembleFive()
    old=bytearray(count)
    new=bytearray(count)
    conditioned_wins=bytearray(count)
    audit_counts=Counter()
    witnesses={}
    for i in range(count):
        seed=start+i
        physical=deal(5,Random(seed))
        win_old,t_old=play(physical,champion,Random(seed+10_000_000),
                           cards_per_turn=1,trace=True)
        win_new,t_new=play(physical,ensemble,Random(seed+10_000_000),
                           cards_per_turn=1,trace=True)
        win_cond,t_cond=play(physical,incumbent,Random(seed+10_000_000),
                             cards_per_turn=1,trace=True)
        old[i],new[i],conditioned_wins[i]=win_old,win_new,win_cond
        assert t_old[:4]==t_new[:4]==t_cond[:4],("nonpublic opening drift",seed)
        if len(t_old)>4:
            tables,mass,score,selected,advantage=public_seed_ensemble_plan_five(t_old[:4])
            audit_counts["reached_endgame"]+=1
            audit_counts["selected_"+selected]+=1
            audit_counts["strict_advantage_mass"]+=advantage
            audit_counts["positive_advantage_prefixes"]+=int(advantage>0)
            if mass:
                audit_counts["conditional_advantage_millionths"]+=round(
                    1000000*advantage/mass)
            if i<audit and tables:
                remaining=[list(h) for h in physical]
                for _before,moves,_after in t_old[:4]:
                    for seat,value in moves:
                        remaining[seat].remove(value)
                for seat,private in enumerate(remaining):
                    pair=tuple(sorted(private))
                    assert pair in tables[seat] and tables[seat][pair] in pair,(
                        "true hand not supported",seed,seat)
        if i<audit:
            for policy_won,trace in ((win_old,t_old),(win_new,t_new),(win_cond,t_cond)):
                assert (independent_replay(physical,trace)>10)==policy_won,seed
                assert all(len(moves)==5 and
                           tuple(p for p,_ in moves)==tuple(range(5))
                           for _target,moves,_new in trace),seed
        if win_new and not win_old:witnesses.setdefault("rescue_vs_champion",seed)
        if win_old and not win_new:witnesses.setdefault("regression_vs_champion",seed)
    r,l,d,h=paired(new,old)
    print("FIVE_PUBLIC_SEED_ENSEMBLE",start,count,
          "old_champion",sum(old),"new_ensemble",sum(new),
          "older_conditioned",sum(conditioned_wins),
          "rescues",r,"regressions",l,
          "delta_pp",round(d,6),"half95_pp",round(h,6),
          "selection",dict(audit_counts),
          "witnesses",witnesses,flush=True)
    return old,new,conditioned_wins,audit_counts


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=30)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
