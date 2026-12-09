"""H347 exact Pareto frontier of first-round rank1 counting versus collisions.

All primary 4/5/6 STANDARD, original 30-card deck. Restrict decisions to
own rank1 multiplicity + prearranged seat; the three-copy holder always
claims, a weakly Pareto optimal action since no other seat can own rank1.
Collisions count any 2 or 3 simultaneous rank1 plays.
This is not an end-to-end game policy objective or victory frontier.
"""
from itertools import product
import json

from h345_first_rank_occupancy_optimum import (
    CAPS,DENOM,evaluate,physical_slot_profiles
)

EXPECTED={
    4:((0,2646),(168,2793),(224,2814),(336,2940),
       (392,2961),(539,3073),(560,3108)),
    5:((0,2116),(90,2296),(180,2476),(270,2656),(360,2836)),
    6:((0,1810),(50,1960),(100,2110),(150,2260),
       (200,2410),(250,2560)),
}


def all_policies(players):
    sizes=CAPS[players]
    n=len(sizes)
    profiles=physical_slot_profiles(sizes)
    for singles in product((0,1),repeat=n):
        for doubles in product((0,1),repeat=n):
            counted,collided,zero=evaluate(
                sizes,singles,doubles,profiles=profiles)
            # Compute three-rank-1 doom separately as it is NOT recoverable.
            doomed=sum(weight for occupancy,weight in profiles.items()
                       if sum(singles[i] if m==1 else
                              doubles[i] if m==2 else
                              1 if m==3 else 0
                              for i,m in enumerate(occupancy))==3)
            yield (collided,counted,doomed,singles,doubles)


def exact_frontier(players):
    """Complete exact non-dominated tradeoff; preferred lower doom on ties."""
    best_at_collision={}
    for collision,counted,doom,a,b in all_policies(players):
        incumbent=best_at_collision.get(collision)
        challenger=(counted,-doom,a,b)
        if incumbent is None or challenger>incumbent:
            best_at_collision[collision]=challenger
    frontier=[]
    best_so_far=-1
    for collision,record in sorted(best_at_collision.items()):
        counted,negative_doom,a,b=record
        if counted>best_so_far:
            frontier.append({
                "collision_placements":collision,
                "counted_rank1_placements":counted,
                "three_copy_rank1_doom_placements":-negative_doom,
                "singles":a,"doubles":b,
            })
            best_so_far=counted
    pairs=tuple((r["collision_placements"],
                 r["counted_rank1_placements"]) for r in frontier)
    assert pairs==EXPECTED[players],(players,pairs)
    assert all(r["three_copy_rank1_doom_placements"]==0 for r in frontier)
    return frontier


def run():
    all_results={}
    for n in CAPS:
        frontier=exact_frontier(n)
        all_results[n]=frontier
        print("H347_EXACT",json.dumps({
            "players":n,"physical_placements":DENOM,
            "all_action_tables":4**n,
            "nondominated_points":frontier,
            "scope":"first reveal only, rank1 multiplicity and seat-index rules",
            "not_full_game_victories":True,
        },sort_keys=True),flush=True)
    return all_results


if __name__=="__main__":
    run()
