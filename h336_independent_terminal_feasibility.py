"""H336: legal-deck 4/5/6 late physical headroom, independent exact oracle.

Analytical OFFLINE upper bound after a frozen champion opening.
The hypothetical perfect coordinator sees actual hidden hands only in an audit,
NEVER to select a playable strategy move. The real games use only own/private
hand plus public action histories.

FOUR: six full rounds completed; ONE four-seat round remains; long seats'
two leftovers each produce 2x2=4 joint options (never an eighth round).
FIVE: four complete rounds, 2x5 private cards, TWO rounds remain.
SIX: three complete rounds, 2x6 private cards, TWO rounds remain.
"""
import argparse
import json
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import (
    omniscient_two_rounds, missing_rank_certificate,
)

STARTS = {4:(6334000000,6334100000),
          5:(6335000000,6335100000),
          6:(6336000000,6336100000)}
CUT = {4:6, 5:4, 6:3}
N=600


def independent_advance(t, values):
    multiplicities=Counter(values)
    while t<=10 and multiplicities[t]==1:
        t+=1
    return t


def independent_exact_oracle(t, residual):
    """A separately coded finite joint-action enumerator; OFFLINE ONLY."""
    n=len(residual)
    if t>10:
        return True
    if n==4:
        if tuple(map(len,residual))!=(2,2,1,1):
            raise ValueError("FOUR expected two optional final cards")
        return any(independent_advance(
            t,(a,b,residual[2][0],residual[3][0]))>10
            for a in residual[0] for b in residual[1])
    if n not in (5,6) or any(len(hand)!=2 for hand in residual):
        raise ValueError("FIVE/SIX must have two remaining cards per seat")
    for firsts in product(*(range(2) for _ in range(n))):
        drawn = tuple(residual[s][choice] for s,choice in enumerate(firsts))
        after = independent_advance(t,drawn)
        if after>10:
            return True
        leftover = tuple(residual[s][1-choice]
                         for s,choice in enumerate(firsts))
        if independent_advance(after,leftover)>10:
            return True
    return False


def audit(players,start,count=N):
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("H336 only preregistered four/five/six physical seeds")
    if not 2<=count<=N:
        raise ValueError("H336 fixed maximum 600 per block")
    incumbent=champion_standard(players)  # FOUR provisional only.
    totals=Counter()
    witnesses={}
    for k in range(count):
        seed=start+k
        original=deal(players,Random(seed))
        assert Counter(v for h in original for v in h) == Counter(
            {v:3 for v in range(1,11)})
        won, transcript = play(original,incumbent,Random(seed+10000000),
                               cards_per_turn=1,trace=True)
        assert won == (independent_replay(original,transcript)>10)
        total_rounds=7 if players==4 else 30//players
        assert len(transcript)<=total_rounds
        for _,moves,_ in transcript:
            assert tuple(s for s,_ in moves)==tuple(range(players))
        if not won:
            assert len(transcript)==total_rounds
        totals["games"]+=1
        totals["incumbent_wins"]+=int(won)
        if len(transcript)<=CUT[players]:
            assert won
            totals["already_won_by_cutoff"]+=1
            totals["oracle_possible"]+=1
            continue
        prefix=transcript[:CUT[players]]
        assert len(prefix)==CUT[players]
        t=prefix[-1][2]
        assert t<=10
        remaining=[list(hand) for hand in original]
        for _before,moves,_after in prefix:
            for seat,card in moves:
                remaining[seat].remove(card)
        residual=tuple(tuple(h) for h in remaining)
        expected=(2,2,1,1) if players==4 else (2,)*players
        assert tuple(map(len,residual))==expected
        # Independent algorithm and archived H134 ceiling MUST agree pointwise.
        feasible=independent_exact_oracle(t,residual)
        assert feasible==omniscient_two_rounds(t,residual), (seed,players)
        impossible_cert=missing_rank_certificate(t,prefix)
        if impossible_cert:
            assert not feasible
        totals["examined_cutoff"]+=1
        totals["missing_rank_impossible"]+=int(impossible_cert)
        totals["oracle_possible"]+=int(feasible)
        totals["oracle_impossible"]+=int(not feasible)
        totals["oracle_possible_but_incumbent_lost"]+=int(feasible and not won)
        totals["oracle_possible_and_incumbent_won"]+=int(feasible and won)
        if won:assert feasible
        if feasible and not won:
            witnesses.setdefault("salvageable_loss",seed)
        elif not feasible:
            witnesses.setdefault("physically_doomed_by_cutoff",seed)
        if players==4 and not won:
            # Only an illustrative *illegal* counterfactual, never part of play.
            rest=[list(h) for h in original]
            for _before,moves,_after in transcript:
                for seat,card in moves:rest[seat].remove(card)
            assert tuple(map(len,rest))==(1,1,0,0)
            ghost=independent_advance(transcript[-1][2],
                                      (rest[0][0],rest[1][0]))>10
            totals["illegal_eighth_would_win"]+=int(ghost)
            if ghost:witnesses.setdefault("illegal_eighth_false_win",seed)
        if (k+1)%100==0:
            print("H336_PROGRESS",players,start,k+1,
                  totals["incumbent_wins"],totals["oracle_possible"],flush=True)
    assert totals["oracle_possible"]==(
        totals["already_won_by_cutoff"]+
        totals["oracle_possible_but_incumbent_lost"]+
        totals["oracle_possible_and_incumbent_won"])
    assert totals["incumbent_wins"]==(
        totals["already_won_by_cutoff"]+
        totals["oracle_possible_and_incumbent_won"])
    result={"players":players,"start":start,"games":count,
            "policy_reference":{4:"H262 provisional corrected",
                                5:"H216",6:"H196"}[players],
            "cutoff_complete_rounds":CUT[players],
            "remaining_full_rounds":1 if players==4 else 2,
            "offline_oracle_not_playable":True,
            "stats":dict(sorted(totals.items())),"witnesses":witnesses}
    print("H336_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int)
    ap.add_argument("games",nargs="?",type=int,default=N)
    a=ap.parse_args()
    audit(a.players,a.start,a.games)
