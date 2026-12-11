"""H511 fresh original 4/5/6: privately certified target exchanged with a
precommitted NEXT-row reservation. Test legal timing vs H506's unconstrained
post-intervention fallback. No policy inspects any opposing unplayed hand.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play, lowest_useful
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import replay
from h506_target_monopoly import target_monopoly, MonopolyTarget

PHASE = {4: 6, 5: 4, 6: 3}
LIMIT = {4: 7, 5: 6, 6: 5}
BLOCKS = {n: (20409700000 + n * 10000, 20409701000 + n * 10000)
          for n in (4, 5, 6)}
MODES = ("champion", "h506_all_any", "h506_all_obsolete",
         "reserve_any", "reserve_obsolete", "reserve_future")


def exact_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.0
    return min(1., 2 * sum(comb(n, j) for j in range(min(rescues, regressions)+1)) / (2**n))


def certifiable(hand, target, history, proposal, mode, players):
    """Pure own-hand/public decision; returns either certificate or None.

    FOUR ends after seven full rows; a reservation needs a real next row.
    The final two extra FOUR cards are NEVER playable.
    """
    if mode not in MODES[3:] or players not in PHASE:
        raise ValueError("H511 standard 4/5/6 only")
    if len(hand) < 2 or proposal == target:
        return None
    if players == 4 and len(history) >= PHASE[4]:
        return None
    if mode == "reserve_obsolete" and proposal >= target:
        return None
    if mode == "reserve_future" and proposal <= target:
        return None
    mine = Counter(hand)[target]
    spent = sum(value == target for _, row, _ in history for _, value in row)
    if not mine or mine + spent != 3:
        return None
    return {"target":target, "reservation":proposal, "owned":mine,
            "public":spent, "round":len(history)+1}


class ReservedMonopoly:
    def __init__(self, players, mode):
        if players not in PHASE or mode not in MODES[3:]:
            raise ValueError("invalid original 4/5/6 policy")
        self.players, self.mode = players, mode
        self.champion = champion_standard(players)
        self.reservations = {}
        self.changed_seats = set()
        self.changes = Counter()
        self.fallbacks = Counter()
        self.first_change = None
        self.reservations_honored = Counter()

    def __call__(self, hand, target, history, seat, rng):
        if seat in self.reservations:
            reserved = self.reservations.pop(seat)
            assert reserved in hand, ("reserved original physical card missing", seat, reserved)
            self.reservations_honored[seat] += 1
            return reserved
        if len(hand) == 1:
            return hand[0]
        if seat in self.changed_seats:
            self.fallbacks["changed_own_seat"] += 1
            return lowest_useful(hand, target, history, seat, rng)
        try:
            proposed = self.champion(hand, target, history, seat, rng)
        except (AssertionError, ValueError, IndexError, KeyError):
            self.fallbacks["undefined_champion_posterior"] += 1
            return lowest_useful(hand, target, history, seat, rng)
        if proposed not in hand:
            raise AssertionError("baseline selected absent own card")
        proof = certifiable(hand, target, history, proposed,
                           self.mode, self.players)
        if proof is None:
            return proposed
        self.reservations[seat] = proposed
        self.changed_seats.add(seat)
        self.changes["total"] += 1
        for label, value in (("rank",target), ("round",len(history)+1),
                             ("seat",seat), ("proposed",proposed),
                             ("owned",proof["owned"])):
            self.changes[label+"_"+str(value)] += 1
        if self.first_change is None:
            self.first_change = (len(history), seat, target, proposed,
                                 proof["owned"], proof["public"])
        return target


def earliest_public_extinction(history):
    """First past-or-current needed rank with all three public copies spent.

    A fully public proof of irreversible failure; no private-hand inference.
    """
    counts = Counter()
    for idx, (before, row, after) in enumerate(history):
        counts.update(value for _,value in row)
        if after <= 10:
            extinguished = [r for r in range(after, 11) if counts[r] == 3]
            if extinguished:
                return {"round":idx+1, "rank":min(extinguished),
                        "target":after, "all":extinguished}
    return None


def independent_scorer(hands, hist, players):
    # Different implementation from game.play's target progression:
    # recompute every played seat and physical copy without relying on
    # the source game engine's returned target values.
    remaining = [Counter(hand) for hand in hands]
    target = 1
    for r, (before, row, after) in enumerate(hist):
        assert before == target
        assert tuple(p for p,_ in row) == tuple(range(players))
        counts = Counter()
        for p,rank in row:
            assert remaining[p][rank] > 0
            remaining[p][rank] -= 1
            counts[rank] += 1
        while target <= 10 and counts[target] == 1:
            target += 1
        assert after == target
        assert r < LIMIT[players]
    assert target>10 or len(hist)==LIMIT[players]
    if players == 4:
        assert sum(map(lambda c:sum(c.values()),remaining)) >= (0 if target>10 else 2)
    return target>10


def trial(players, start, games=300):
    if players not in PHASE or start not in BLOCKS[players] or not 2 <= games <= 300:
        raise ValueError("H511 reserved source-only new cohorts")
    flags = {m:bytearray(games) for m in MODES}
    changes = {m:Counter() for m in MODES[1:]}
    fallback = {m:Counter() for m in MODES[1:]}
    observed = Counter()
    extinction = {m:Counter() for m in MODES}
    examples = {}
    for i in range(games):
        seed = start+i
        hands = deal(players, Random(seed))
        assert list(map(len,hands)) == ([8,8,7,7] if players==4 else [30//players]*players)
        assert Counter(v for h in hands for v in h)==Counter({r:3 for r in range(1,11)})
        histories={}
        for mode in MODES:
            if mode=="champion":
                policy=champion_standard(players)
            elif mode.startswith("h506_"):
                policy=MonopolyTarget(players, "all_any" if mode.endswith("any") else "all_obsolete")
            else:
                policy=ReservedMonopoly(players,mode)
            won,hist=play(hands,policy,Random(seed+10000000),
                          cards_per_turn=1,trace=True)
            assert replay(hands,hist,players)==won
            assert independent_scorer(hands,hist,players)==won
            flags[mode][i]=int(won)
            histories[mode]=hist
            if mode!="champion":
                changes[mode].update(policy.changes)
                fallback[mode].update(policy.fallback if mode.startswith("h506_") else policy.fallbacks)
                if policy.first_change is not None:
                    index,seat,t,proposal,own,spent=policy.first_change
                    assert t!=proposal and own+spent==3
                    assert hist[:index]==histories["champion"][:index]
                    observed[mode+"_different"]+=1
                else:
                    assert hist==histories["champion"]
            if mode.startswith("reserve_"):
                # A winning intervention can end the game immediately;
                # then an unplayed reservation is legal, not a protocol leak.
                if policy.reservations:
                    assert won, "unfinished reservation in a completed losing game"
                assert (sum(policy.reservations_honored.values()) +
                        len(policy.reservations) == policy.changes["total"])
            dead=earliest_public_extinction(hist)
            if dead:
                assert not won
                extinction[mode]["dead"]+=1
                extinction[mode]["round_"+str(dead["round"])]+=1
                extinction[mode]["rank_"+str(dead["rank"])]+=1
                extinction[mode]["target_"+str(dead["target"])]+=1
                if dead["round"] < LIMIT[players]:
                    extinction[mode]["before_last_row"]+=1
            elif not won:
                extinction[mode]["horizon_not_publicly_dead"]+=1
        for mode in MODES[1:]:
            if histories[mode]!=histories["champion"]:
                observed[mode+"_history_diverged"]+=1
                if flags[mode][i]>flags["champion"][i]:
                    examples.setdefault(mode+"_rescue",seed)
                if flags[mode][i]<flags["champion"][i]:
                    examples.setdefault(mode+"_regression",seed)
        if (i+1)%50==0:
            print("H511_PROGRESS",players,start,i+1,flush=True)
    wins={m:int(sum(f)) for m,f in flags.items()}
    against={}
    for mode in MODES[1:]:
        r=sum(a==1 and b==0 for a,b in zip(flags[mode],flags["champion"]))
        d=sum(a==0 and b==1 for a,b in zip(flags[mode],flags["champion"]))
        assert r-d==wins[mode]-wins["champion"]
        against[mode]={"rescues":r,"regressions":d,"net":r-d,
                       "paired_two_sided_p":exact_p(r,d)}
    result={"experiment":"H511","players":players,"start":start,"games":games,
            "wins":wins,"against_champion":against,
            "changes":{m:dict(v) for m,v in changes.items()},
            "fallback":{m:dict(v) for m,v in fallback.items()},
            "observed":dict(observed),"extinction":{m:dict(v) for m,v in extinction.items()},
            "examples":examples,"flags_hex":{m:bytes(f).hex() for m,f in flags.items()},
            "original_deal_replayed":True,"independent_scorer":True,
            "status":"new frozen development, not championship holdouts"}
    print("H511_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--players",type=int,choices=(4,5,6),required=True)
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=300)
    a=ap.parse_args()
    trial(a.players,a.start,a.games)
