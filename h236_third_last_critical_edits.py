"""H236: third-last-round exact one-seat physical rescue atlas for STANDARD.

A RETROSPECTIVE oracle audit, not a live strategy. Real opponent hands never
enter decisions during the game; they enter only postgame counterfactuals.
"""
import argparse
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h224_terminal_repair_atlas import residual_after_public
from h233_three_round_repair_atlas import CUT3, SIZES, LAST3, consume, independent_advance
from h235_public_extinction_anatomy import first_fatal_public_extinction
from standard_champions import champion_standard

STARTS = {4:(1681400000,1682400000),
          5:(1681500000,1682500000),
          6:(1681600000,1682600000)}
COUNT = {4:300,5:300,6:150}


def single_edit_geometry(target, residual, played, spent):
    """Exhaustively test changing exactly one actor's current card."""
    if not 4 <= len(residual) <= 6 or len(residual) != len(played):
        raise ValueError("one action per FOUR/FIVE/SIX active seat")
    if not 1 <= target <= 10 or any(not 1 <= len(h) <= 3 for h in residual):
        raise ValueError("invalid target or number of remaining cards")
    if any(x not in h for x,h in zip(played,residual)):
        raise ValueError("nonphysical original choice")
    copies = Counter(x for h in residual for x in h)
    if any(spent[v] < 0 or spent[v]+copies[v] != 3
           for v in range(1,11)):
        raise ValueError("original 30-card deck violation")
    if any(spent[v]==3 for v in range(target,11)):
        raise ValueError("necessary rank already extinct before cut")
    after = independent_advance(target,played)
    old = bool(after>10 or omniscient_two_rounds(after,consume(residual,played)))
    future_spent = spent + Counter(played)
    dead = tuple(v for v in range(after,11) if future_spent[v]==3)
    if old and dead:
        raise AssertionError("dead needed rank and physical win impossible")
    culprits = {s for s,v in enumerate(played) if v in dead}
    rescue=[]
    if not old:
        for s,hand in enumerate(residual):
            for card in sorted(set(hand)):
                if card==played[s]:continue
                trial=list(played)
                trial[s]=card
                nxt=independent_advance(target,trial)
                possible=(nxt>10 or omniscient_two_rounds(nxt,consume(residual,trial)))
                if possible:
                    rescue.append((s,card,nxt))
                    if dead and s not in culprits:
                        # If the only remaining copy was played ONCE, an outsider
                        # can supply a missing earlier rank and thereby count it
                        # before its disappearance. Duplicate fatalities cannot
                        # be reversed by changing any outsider.
                        if any(played.count(v)!=1 for v in dead) or nxt<=max(dead):
                            raise AssertionError("impossible outsider rescue")
    return dict(old_possible=old,dead=dead,culprits=tuple(sorted(culprits)),
                rescue=tuple(rescue),after=after)


def cohort(players,start,count=None,audit=8):
    if players not in COUNT or start not in STARTS[players]:
        raise ValueError("nonregistered original STANDARD seed family")
    count=COUNT[players] if count is None else count
    if not 2<=count<=COUNT[players] or not 0<=audit<=count:
        raise ValueError("nonregistered cohort length")
    champion=champion_standard(players)
    stats=Counter()
    witnesses={}
    for k in range(count):
        seed=start+k
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==SIZES[players]
        won,trace=play(hands,champion,Random(seed+10000000),
                       trace=True,cards_per_turn=1)
        if k<audit or (not won and k%79==0):
            assert (independent_replay(hands,trace)>10)==won
        for r,(_,moves,_) in enumerate(trace):
            expected=tuple(s for s,n in enumerate(SIZES[players]) if n>r)
            assert tuple(s for s,_ in moves)==expected
        stats["games"]+=1
        stats["actual_wins"]+=int(won)
        cut=CUT3[players]
        if len(trace)<=cut:
            assert won
            stats["won_before_cut"]+=1
            continue
        prefix=trace[:cut]
        if first_fatal_public_extinction(prefix):
            assert not won
            stats["already_dead_at_cut"]+=1
            continue
        residual=residual_after_public(hands,prefix)
        assert tuple(map(len,residual))==LAST3[players]
        target,moves,after=trace[cut]
        played=tuple(v for _,v in moves)
        spent=Counter(v for _,moves,_ in prefix for _,v in moves)
        result=single_edit_geometry(target,residual,played,spent)
        assert result["after"]==after
        assert not won or result["old_possible"]
        stats["alive_at_cut"]+=1
        stats["original_two_round_possible"]+=int(result["old_possible"])
        dead=result["dead"]
        fatal=bool(dead)
        stats["new_fatal_third_last"]+=int(fatal)
        if fatal:
            n=played.count(dead[0])
            stats["fatal_simultaneous"]+=int(n>=2)
            stats["fatal_singleton"]+=int(n==1)
            stats["fatal_triple"]+=int(n==3)
            stats["fatal_future"]+=int(dead[0]>after)
            stats["fatal_target"]+=int(dead[0]==after)
            stats["multiple_newly_dead"]+=int(len(dead)>1)
            witnesses.setdefault("first_fatal",seed)
        rescue=result["rescue"]
        if rescue:
            stats["one_seat_recoverable"]+=1
            stats["fatal_one_seat_recoverable"]+=int(fatal)
            stats["nonfatal_one_seat_recoverable"]+=int(not fatal)
            stats["total_rescuing_choices"]+=len(rescue)
            stats["rescuing_seats"]+=len({s for s,_,_ in rescue})
            stats["same_target_rescue"]+=int(any(nxt==after for _,_,nxt in rescue))
            if fatal:
                outsiders=[(s,card,nxt) for s,card,nxt in rescue
                           if s not in result["culprits"]]
                stats["fatal_outsider_rescue"]+=int(bool(outsiders))
                stats["fatal_culprit_rescue"]+=int(any(
                    s in result["culprits"] for s,_,_ in rescue))
                witnesses.setdefault("outsider_prerequisite_rescue",seed) if outsiders else None
            witnesses.setdefault("fatal_rescue" if fatal else "nonfatal_rescue",seed)
        elif not result["old_possible"]:
            stats["not_one_seat_recoverable"]+=1
        if (k+1)%100==0:
            print("H236_PROGRESS",players,start,k+1,flush=True)
    assert count==(stats["won_before_cut"]+stats["already_dead_at_cut"]+
                   stats["alive_at_cut"])
    assert stats["new_fatal_third_last"]==(
        stats["fatal_simultaneous"]+stats["fatal_singleton"])
    assert stats["one_seat_recoverable"]==(
        stats["fatal_one_seat_recoverable"]+stats["nonfatal_one_seat_recoverable"])
    print("H236_COMPLETE",players,start,count,"stats",
          dict(sorted(stats.items())),"witnesses",witnesses,flush=True)
    return stats

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",nargs="?",type=int)
    x=p.parse_args()
    cohort(x.players,x.start,x.count)
