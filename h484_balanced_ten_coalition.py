"""H484: publicly balanced half-coalition for terminal rank-ten, original 4/5/6 STANDARD.

An openly preagreed half of seats may play its OWN 10; others choose minimum.
All earlier actions use separate, genuine qualified champion instances.
No post-deal talk, secret teammate hand, or simultaneous move is inspected.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import replay

RESPONSE = {4: 6, 5: 4, 6: 3}  # zero-based: FOUR final; FIVE/SIX penultimate
BLOCKS = {n: (20408800000 + 10000*n, 20408801000 + 10000*n)
          for n in (4, 5, 6)}


def coalition(players):
    """Public fixed half-group before dealing."""
    if players not in RESPONSE:
        raise ValueError("only 4/5/6 one-card standard")
    return frozenset(range(players//2))


class H484TenMutex:
    """Compare public predeal pilot with fixed half-coalition, no signaling."""
    def __init__(self, players, mode):
        if players not in RESPONSE or mode not in ("balanced", "pilot"):
            raise ValueError("valid 4/5/6 standard and frozen mode required")
        self.players = players
        self.mode = mode
        self.champion = champion_standard(players)

    def __call__(self, hand, target, history, seat, rng):
        stage = len(history)
        if stage == RESPONSE[self.players] and target == 10:
            if ((self.mode == "pilot" and seat == 0) or
                (self.mode == "balanced" and seat in coalition(self.players))) and 10 in hand:
                return 10
            return min(hand)
        # FIVE/SIX final row has exactly one physically compulsory card.
        # This avoids feeding a changed penultimate prefix into a posterior
        # conditioned on the champion's OWN different decision rule.
        if stage > RESPONSE[self.players] and len(hand) == 1:
            return hand[0]
        return self.champion(hand, target, history, seat, rng)


def score_rank10_terminal(copies, mode):
    """Exact H484 two-row rank-ten allocation scoring for FIVE/SIX only.

    copies[i] is the count of rank 10 in that seat's two remaining cards,
    hence each count lies in {0,1,2}; total 10s <= original-deck limit 3.
    Other cards are all <10 at public target10.
    """
    assert mode in ("balanced", "pilot")
    assert all(0 <= v <= 2 for v in copies)
    assert 0 <= sum(copies) <= 3
    played = [bool(v == 2 or (v > 0 and
              ((mode == "pilot" and i == 0) or
               (mode == "balanced" and i in coalition(len(copies))))))
              for i,v in enumerate(copies)]
    if sum(played) == 1:
        return True
    if sum(played) >= 2:
        # A collision consumes every played ten but does not advance 10.
        # The final compulsory row succeeds iff exactly one ten remains.
        return sum(copies) - sum(played) == 1
    # No ten this response: the forced final row wins iff one remains.
    return sum(copies) == 1


def paired_p(rescues, regressions):
    m = rescues + regressions
    return (min(1.0, 2 * sum(comb(m,k) for k in
            range(min(rescues,regressions)+1)) / (2**m)) if m else 1.0)


def residual_after_prefix(original, prefix):
    """Auditor ONLY. Do not give these cross-seat cards to a live policy."""
    remaining = [list(h) for h in original]
    for _before, moves, _after in prefix:
        for seat, value in moves:
            remaining[seat].remove(value)
    return remaining


def trial(players, start, games=300):
    if players not in RESPONSE or start not in BLOCKS[players]:
        raise ValueError("only registered original 4/5/6 development blocks")
    if not 2 <= games <= 300:
        raise ValueError("2-300 games per frozen block required")
    flags = {name:bytearray(games) for name in
             ("champion", "balanced", "pilot")}
    counters=Counter()
    witnesses={}
    for k in range(games):
        seed=start+k
        hands=deal(players, Random(seed))
        expected=[8,8,7,7] if players==4 else [30//players]*players
        assert list(map(len,hands))==expected
        assert Counter(v for h in hands for v in h)==Counter({
            v:3 for v in range(1,11)})
        histories={}
        policies={"champion":champion_standard(players),
                  "balanced":H484TenMutex(players,"balanced"),
                  "pilot":H484TenMutex(players,"pilot")}
        for name, policy in policies.items():
            win, history=play(hands,policy,Random(seed+10000000),
                              trace=True,cards_per_turn=1)
            assert replay(hands,history,players)==win
            flags[name][k]=int(win)
            histories[name]=history
            assert len(history)<=({4:7,5:6,6:5}[players])
            if not win:
                assert len(history)==({4:7,5:6,6:5}[players])
            for _t, moves, _a in history:
                assert tuple(s for s,_v in moves)==tuple(range(players))
        a,b,c=(histories[name] for name in ("champion","balanced","pilot"))
        response=RESPONSE[players]
        # Both challengers share every earlier action with the champion.
        for h in (b,c):
            assert h[:min(len(a),len(h),response)]==a[:min(len(a),len(h),response)]
        # They also share the entire earlier phase with one another.
        assert b[:min(len(b),len(c),response)]==c[:min(len(b),len(c),response)]
        if len(a)>response and a[response][0]==10:
            counters["public_target10_response"]+=1
            remaining=residual_after_prefix(hands,a[:response])
            ten_counts=tuple(hand.count(10) for hand in remaining)
            counters["pilot_owns10"]+=int(ten_counts[0]>0)
            counters["coalition_owns10"]+=int(any(ten_counts[j] for j in coalition(players)))
            counters["ten_copies_0"]+=int(sum(ten_counts)==0)
            counters["ten_copies_1"]+=int(sum(ten_counts)==1)
            counters["ten_copies_2"]+=int(sum(ten_counts)==2)
            counters["ten_copies_3"]+=int(sum(ten_counts)==3)
            if players in (5,6):
                assert bool(flags["balanced"][k])==score_rank10_terminal(
                    ten_counts,"balanced"), (seed,ten_counts,"balanced")
                assert bool(flags["pilot"][k])==score_rank10_terminal(
                    ten_counts,"pilot"), (seed,ten_counts,"pilot")
                # Balanced and pilot are not pointwise ordered.
                if ten_counts[0]>0:
                    assert flags["pilot"][k], (seed,ten_counts)
                if flags["pilot"][k] and not flags["balanced"][k]:
                    counters["pilot_over_balanced"]+=1
                    witnesses.setdefault("pilot_over_balanced",seed)
                if flags["balanced"][k] and not flags["pilot"][k]:
                    counters["balanced_over_pilot"]+=1
                    witnesses.setdefault("balanced_over_pilot",seed)
        for name in ("balanced","pilot"):
            if flags[name][k] and not flags["champion"][k]:
                witnesses.setdefault(name+"_rescue",seed)
            if flags["champion"][k] and not flags[name][k]:
                witnesses.setdefault(name+"_regression",seed)
        if (k+1)%50==0:
            print("H484_PROGRESS",players,start,k+1,flush=True)
    wins={name:sum(f) for name,f in flags.items()}
    against={}
    for candidate in ("balanced","pilot"):
        rescues=sum(a and not b for a,b in zip(flags[candidate],
                                                flags["champion"]))
        regressions=sum(b and not a for a,b in zip(flags[candidate],
                                                   flags["champion"]))
        against[candidate]={"rescues":rescues,"regressions":regressions,
                            "exact_p":paired_p(rescues,regressions)}
    out={"experiment":"H484","players":players,"start":start,"games":games,
         "wins":wins, "flags_hex":{name:bytes(f).hex()
                                for name,f in flags.items()},
         "versus_champion":against,
         "counters":dict(counters),"witnesses":witnesses,
         "status":"Fresh paired development only; no holdout or promotion"}
    print("H484_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,required=True,choices=(4,5,6))
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=300)
    args=p.parse_args()
    trial(args.players,args.start,args.games)
