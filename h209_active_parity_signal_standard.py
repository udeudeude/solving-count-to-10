"""H209: active one-bit signaling by *legal* first-round collateral.

A player with exactly one 1 outside the original first-round charter prefers
one parity of expendable non-one rank; a nonholder prefers the other. No
first-round rank-one claimant changes. The resulting attributed public plays
are decoded by a prearranged one-bit rule on a subsequent stalled round.

A changed opening needs its OWN coherent Bayesian endgame; this experiment
reports label accuracy, offline physical feasibility, and naive full-game
outcomes, but cannot promote any champion.
"""
import argparse
from collections import Counter
from random import Random

from game import deal, play
from h186_count_certificate_standard import CHARTERS, SIZES
from h202_zero_claim_rescue_standard import H202ZeroClaimCharter, SCHEDULE, paired_p
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay

MODES = ("even_holder", "odd_holder")
VALIDATION_STARTS = {
    4: (1250400000,1251400000), 5:(1250500000,1251500000),
    6: (1250600000,1251600000),
}
PHYSICAL_STARTS = {
    4:(1252400000,1253400000), 5:(1252500000,1253500000),
    6:(1252600000,1253600000),
}


def outsiders(players):
    return tuple(i for i in range(players) if i not in CHARTERS[players])


def positive_parity(mode):
    if mode not in MODES:
        raise ValueError("frozen H209 signal only")
    return 0 if mode == "even_holder" else 1


def choose_collateral(hand, mode, has_one):
    """Only own cards, no opponents or simulated world knowledge."""
    counts=Counter(x for x in hand if x != 1)
    if not counts:
        raise AssertionError("first-round noncharter hand needs non-one collateral")
    desired = positive_parity(mode) if has_one else 1-positive_parity(mode)
    viable = [v for v in counts if v % 2 == desired]
    available = viable if viable else list(counts)
    # Local duplication protects a surviving physical copy; larger ranks
    # avoid exhausting small ranks. This does NOT certify global safety.
    return max(available,key=lambda v:(counts[v]>=2,v))


def claimant(players, moves, mode):
    assert tuple(s for s,_ in moves) == tuple(range(players))
    assert all(v != 1 for _s,v in moves)
    parity=positive_parity(mode)
    observed=dict(moves)
    candidates=[s for s in outsiders(players) if observed[s]%2==parity]
    return (candidates or list(outsiders(players)))[0]


def missing_seat(players,moves,mode):
    """Only issue an identification certificate with one observed opposite bit.

    This is a FALLIBLE statistical signal, not a logical absence proof.
    The distinct third-round certificate after an unsuccessful solo attempt
    remains deductively exact.
    """
    if players not in (5,6):
        return None
    observed=dict(moves)
    wrong=[s for s in outsiders(players)
           if observed[s]%2 != positive_parity(mode)]
    return wrong[0] if len(wrong)==1 else None


class H209Signal:
    def __init__(self, players, mode):
        if players not in SIZES or mode not in MODES:
            raise ValueError("FOUR/FIVE/SIX one-card and two frozen modes only")
        self.players,self.mode=players,mode
        self.reference=H202ZeroClaimCharter(players)

    def __call__(self, hand, target, history, seat, rng):
        ordinary=self.reference(hand,target,history,seat,rng)
        if target!=1:
            return ordinary
        if not history:
            if seat not in CHARTERS[self.players] and hand.count(1)<2:
                return choose_collateral(hand,self.mode,1 in hand)
            return ordinary
        if any(v==1 for _s,v in history[0][1]) or len(history)>2:
            return ordinary
        if len(history)==1:
            selected=claimant(self.players,history[0][1],self.mode)
        else:
            failed=claimant(self.players,history[0][1],self.mode)
            selected=next(s for s in outsiders(self.players) if s!=failed)
        if seat==selected and 1 in hand:
            return 1
        if ordinary!=1:
            return ordinary
        choices=Counter(v for v in hand if v!=1)
        assert choices, "rank-one suppression requires a non-one alternative"
        return max(choices,key=lambda v:(choices[v]>=2,v))


def validate(players,start,n=20000):
    assert players in SIZES and start in VALIDATION_STARTS[players]
    base=H202ZeroClaimCharter(players)
    modes={m:H209Signal(players,m) for m in MODES}
    stat=Counter()
    witness={}
    for offset in range(n):
        seed=start+offset
        hands=deal(players,Random(seed))
        expected=lambda policy: tuple((seat,policy(tuple(h),1,(),seat,Random(0)))
                                      for seat,h in enumerate(hands))
        old=expected(base)
        new={mode:expected(p) for mode,p in modes.items()}
        old_claims=[s for s,v in old if v==1]
        for mode,moves in new.items():
            assert [s for s,v in moves if v==1]==old_claims, (seed,mode)
            stat[(mode,"altered_first")] += int(moves != old)
        if old_claims:
            continue
        stat["zero_worlds"]+=1
        actual=tuple(s for s in outsiders(players) if 1 not in hands[s])
        assert all(hands[s].count(1)==1 for s in outsiders(players) if 1 in hands[s])
        assert all(1 not in hands[s] for s in CHARTERS[players])
        assert len(actual)==(0 if players==4 else 1), (players,seed,actual)
        first=SCHEDULE[players][0]
        stat["fixed_hit"]+=int(1 in hands[first])
        for mode,moves in new.items():
            chosen=claimant(players,moves,mode)
            stat[(mode,"claim_hit")]+=int(1 in hands[chosen])
            guess=missing_seat(players,moves,mode)
            stat[(mode,"missing_issued")]+=int(guess is not None)
            stat[(mode,"missing_correct")]+=int(guess is not None and guess in actual)
            if guess is not None and guess not in actual:
                witness.setdefault((mode,"bad_certificate"),seed)
            if 1 in hands[chosen] and 1 not in hands[first]:
                stat[(mode,"rescued_claim")]+=1
            if 1 not in hands[chosen] and 1 in hands[first]:
                stat[(mode,"lost_claim")]+=1
    print("H209_SIGNAL",players,start,n,"counts",dict(stat),
          "witness",{str(k):v for k,v in witness.items()},flush=True)
    if players in (5,6):
        for mode in MODES:
            r=stat[(mode,"rescued_claim")]
            l=stat[(mode,"lost_claim")]
            print("H209_SIGNAL_PAIRED",players,start,mode,
                  "rescued",r,"lost",l,"p",paired_p(r,l),flush=True)
    return stat


def physical(players,start,n=1000,audit=8):
    assert players in SIZES and start in PHYSICAL_STARTS[players] and n>=2
    rules={"fixed":H202ZeroClaimCharter(players)}
    rules.update({m:H209Signal(players,m) for m in MODES})
    feasible={m:bytearray(n) for m in rules}
    actual={m:bytearray(n) for m in rules}
    stat=Counter()
    witness={}
    for offset in range(n):
        seed=start+offset
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==SIZES[players]
        public={}
        for mode,rule in rules.items():
            target,opening,residual=opening_only(hands,players,rule)
            can=omniscient_two_rounds(target,residual)
            feasible[mode][offset]=int(can)
            public[mode]=opening
            assert not fatal_public_rank(target,opening) or not can
            stat[(mode,"rankone_by_second")]+=int(any(after>1
                   for _before,_moves,after in opening[:2]))
            won,history=play(hands,rule,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            actual[mode][offset]=int(won)
            assert history[:len(opening)]==opening
            assert not won or can
            if offset<audit or offset%211==0:
                assert (independent_replay(hands,history)>10)==won
                assert all(tuple(s for s,_v in moves) ==
                    tuple(s for s,h in enumerate(hands) if len(h)>rnd)
                    for rnd,(_b,moves,_a) in enumerate(history))
        for mode in MODES:
            assert [s for s,v in public[mode][0][1] if v==1]==[
                s for s,v in public["fixed"][0][1] if v==1]
            stat[(mode,"opening_changed")]+=int(public[mode]!=public["fixed"])
            for metric,bits in (("physical",feasible),("actual",actual)):
                if bits[mode][offset] and not bits["fixed"][offset]:
                    witness.setdefault((mode,metric,"rescue"),seed)
                if bits["fixed"][offset] and not bits[mode][offset]:
                    witness.setdefault((mode,metric,"loss"),seed)
    print("H209_PHYSICAL",players,start,n,"feasible",
          {m:sum(a) for m,a in feasible.items()},
          "actual_naive",{m:sum(a) for m,a in actual.items()},
          "stat",{str(k):v for k,v in stat.items()},
          "witness",{str(k):v for k,v in witness.items()},flush=True)
    for metric,bits in (("physical",feasible),("actual_naive",actual)):
        for mode in MODES:
            r=sum(a and not b for a,b in zip(bits[mode],bits["fixed"]))
            l=sum(b and not a for a,b in zip(bits[mode],bits["fixed"]))
            print("H209_PAIRED",players,start,metric,mode,"rescues",r,
                  "regressions",l,"delta_pp",100*(r-l)/n,
                  "p",paired_p(r,l),flush=True)
    return feasible,actual


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("task",choices=("validate","physical"))
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int)
    ap.add_argument("--count",type=int,default=None)
    args=ap.parse_args()
    if args.task=="validate":
        validate(args.players,args.start,args.count or 20000)
    else:
        physical(args.players,args.start,args.count or 1000)
