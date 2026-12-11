"""H470 exact two-round obsolete-card order channel and original-deck census.

Mathematics: a,b distinct and both < target, so exchanging their order
across consecutive full simultaneous rounds cannot change either target
update when all other players' two row actions remain fixed. Both possible
send sequences consume the identical private cards. The encoded order is
publicly attributable after the second row but is not automatically an
unambiguous message from a sender lacking a publicly certified opportunity.

Exploration: count privately eligible decision points under genuine frozen
FOUR H384, FIVE H398, SIX H196 originals. All inspection of other hands
occurs ONLY in offline after-the-fact physical mathematics verification.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

STARTS = {4:20407940000, 5:20407950000, 6:20407960000}
LIMITS = {4:7, 5:6, 6:5}
GAMES = 300


def advance(target, played):
    """Independent exact simultaneous singleton counting, bounded by ten."""
    counts = Counter(played)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def audit_two_round_swap(hands, target, seat, a, b):
    """Original physical, fixed-other-actions conditional theorem witness.

    hands is the complete offline ORIGINAL residual after the actual public
    prefix; it is NEVER passed to either a live policy or a proposed decoder.
    Other seats each play their smallest two physical cards in order.
    """
    n=len(hands)
    assert n in STARTS and a<b<target and a in hands[seat] and b in hands[seat]
    assert all(len(h)>=3 for h in hands)
    variants=[]
    for first,second in ((a,b),(b,a)):
        own = [list(h) for h in hands]
        at=target
        stages=[]
        for v in (first,second):
            moves=[]
            for s,h in enumerate(own):
                card=v if s==seat else min(h)
                assert card in h
                moves.append((s,card))
            for s,card in moves:
                own[s].remove(card)
            at = advance(at,[c for _s,c in moves])
            stages.append(at)
        variants.append((tuple(stages),tuple(tuple(sorted(h)) for h in own)))
    assert variants[0] == variants[1], (n,target,seat,a,b,variants)
    t1,t2=variants[0][0]
    # A genuine two-round signal needs the game to reach row 2. A signal
    # usable in row 3 additionally needs the game to survive row 2.
    return dict(targets=(t1,t2),can_complete_two=t1<=10,
                has_third_decision=t2<=10)


class PrivateEligibilityObserver:
    """Instrument only own-card eligibility; preserve champion choice exactly."""
    def __init__(self,players):
        self.players=players
        self.baseline=champion_standard(players)
        self.eligible=[]

    def __call__(self,hand,target,history,seat,rng):
        step=len(history)
        if step<=LIMITS[self.players]-3 and target<=10:
            old=sorted(set(x for x in hand if x < target))
            if len(old)>=2:
                self.eligible.append((step,seat,target,old[0],old[1]))
        return self.baseline(hand,target,history,seat,rng)


def physical_residual(hands,history,step):
    rem=[list(h) for h in hands]
    for _before,moves,_after in history[:step]:
        for seat,rank in moves:
            rem[seat].remove(rank)
    return tuple(tuple(h) for h in rem)


def census(players,start,games=GAMES):
    if players not in STARTS or start!=STARTS[players] or not 2<=games<=GAMES:
        raise ValueError("frozen original development starts and sizes only")
    summary=Counter()
    rounds=Counter()
    witnesses=[]
    for i in range(games):
        seed=start+i
        hands=deal(players,Random(seed))
        expected=(8,8,7,7) if players==4 else (30//players,)*players
        assert tuple(map(len,hands))==expected
        assert Counter(x for h in hands for x in h)==Counter({v:3 for v in range(1,11)})
        wrapper=PrivateEligibilityObserver(players)
        win,history=play(hands,wrapper,Random(seed+10_000_000),
                         cards_per_turn=1,trace=True)
        assert (independent_replay(hands,history)>10)==win
        assert len(history)<=LIMITS[players]
        assert all(tuple(seat for seat,_c in moves)==tuple(range(players))
                   for _t,moves,_a in history)
        if not win:assert len(history)==LIMITS[players]
        # A separate, uninstrumented champion must have IDENTICAL transcript.
        # This guards against an observer inadvertently influencing choices.
        win2,history2=play(hands,champion_standard(players),
                           Random(seed+10_000_000),cards_per_turn=1,trace=True)
        assert (win,history)==(win2,history2)
        summary["games"]+=1
        summary["wins"]+=int(win)
        summary["observed_full_rounds"]+=len(history)
        if wrapper.eligible:
            summary["games_with_eligible_sender"]+=1
        for step,seat,target,a,b in wrapper.eligible:
            assert step<len(history)
            old=physical_residual(hands,history,step)
            assert a in old[seat] and b in old[seat] and a<b<target
            result=audit_two_round_swap(old,target,seat,a,b)
            summary["eligible_private_sender_positions"]+=1
            summary["two_round_physically_continue"]+=int(result["can_complete_two"])
            summary["third_round_physically_continue"]+=int(result["has_third_decision"])
            rounds[str(step+1)]+=1
            if len(witnesses)<4:
                witnesses.append(dict(seed=seed,round=step+1,seat=seat,
                    original_target=target,obsolete_pair=(a,b),
                    two_row_targets=result["targets"],
                    can_complete_two=result["can_complete_two"],
                    has_third_decision=result["has_third_decision"]))
        if i%50==49:print("H470_PROGRESS",players,i+1,flush=True)
    out=dict(experiment="H470",players=players,start=start,games=games,
       original_30_card_dealer=True,champion_unmodified=True,
       original_physical_independent_replay=True,
       mathematical_conditional_swap_verified=True,
       counts=dict(summary),eligible_by_round=dict(sorted(rounds.items())),
       first_verified_witnesses=witnesses,
       caution="Conditional fixed-other-actions commutation only; eligibility is private, not a ready-made publicly recognizable bit channel")
    print("H470_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,required=True,choices=(4,5,6))
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    a=p.parse_args()
    census(a.players,a.start,a.games)
