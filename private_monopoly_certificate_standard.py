"""STANDARD FOUR/FIVE/SIX: sound private numerical monopoly shield.

At any nonterminal simultaneous one-card round, player p considers normal
choice v. If v is the LAST remaining physical copy of value v, and a needed
lower value u between current target and v-1 is held EXCLUSIVELY by p, then
playing v cannot win: p cannot simultaneously play u, nobody else can supply
u, and the last v is discarded irretrievably. A predeal legal policy can
change that demonstrably doomed action without ever regressing the old
policy's victories. This extends the distant-last-copy certificate to a
private information / temporal Hall obstruction.

The certificate uses ONLY p's own hand, attributed public past plays and the
known three-copy deck. No other current hand is examined during gameplay.
The outside paired-deal evaluator MAY inspect hands to audit proof claims.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from standard_champions import baseline_standard
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


def certificate(hand, target, history, normal, active):
    """Return (reason, blocking_prerequisite) or None. Pure private/public."""
    owned = Counter(hand)
    shown = Counter(value for _before,moves,_after in history
                    for _seat,value in moves)
    if normal not in owned or shown[normal]!=2 or normal<target:
        return None
    if normal >= target+active:
        return ("too_far",None)
    for needed in range(target,normal):
        if owned[needed] > 0 and owned[needed] == 3-shown[needed]:
            return ("private_monopoly",needed)
    return None


def active_count(players, round_index):
    if players==4:
        return 4 if round_index<7 else (2 if round_index==7 else 0)
    if players==5:
        return 5 if round_index<6 else 0
    if players==6:
        return 6 if round_index<5 else 0
    raise ValueError("STANDARD only, four/five/six")


def public_fallback(hand,target):
    options=sorted(set(hand))
    eligible=[v for v in options if v>=target]
    return eligible[0] if eligible else options[0]


@dataclass(frozen=True)
class PrivateMonopolyShield:
    players:int
    reference:object

    def __post_init__(self):
        if self.players not in (4,5,6):
            raise ValueError("only 4/5/6 STANDARD")
    def __call__(self,hand,target,history,player,rng):
        # Baseline may reject a transcript after a previous certified
        # override. That baseline transcript was already provably doomed;
        # fallback remains fully legal without inventing a posterior.
        try:
            normal=self.reference(hand,target,history,player,rng)
        except (AssertionError,ValueError):
            normal=public_fallback(hand,target)
        if normal not in hand:
            raise AssertionError(("reference/fallback card absent",player,normal))
        if len(set(hand))<2:
            return normal
        cert=certificate(hand,target,history,normal,
                         active_count(self.players,len(history)))
        if cert is None:
            return normal
        reason,u=cert
        if reason=="private_monopoly":
            # p holds ALL remaining copies of u. Choosing u is uniquely
            # attributable this round: no other seat could play that value.
            assert u in hand and u != normal
            return u
        # Distant last copy is also a certified fatal baseline action.
        # Preserve a nonfatal candidate whenever one exists.
        options=sorted(set(hand)-{normal})
        return min(options,key=lambda v:(v<target,abs(v-target),v))


def cohort(players,start,count,audit=24):
    baseline=baseline_standard(players)
    guard=PrivateMonopolyShield(players,baseline)
    old,new=bytearray(count),bytearray(count)
    first={}
    events=Counter()
    for i in range(count):
        seed=start+i
        hands=deal(players,Random(seed))
        a,old_trace=play(hands,baseline,Random(seed+10_000_000),
                         cards_per_turn=1,trace=True)
        b,new_trace=play(hands,guard,Random(seed+10_000_000),
                         cards_per_turn=1,trace=True)
        old[i],new[i]=a,b
        assert not(a and not b),("no-regret certificate disproved",players,seed)
        if old_trace!=new_trace:
            first.setdefault("changed",seed)
            round_number=next(k for k,(x,y) in enumerate(zip(old_trace,new_trace))
                              if x!=y)
            assert old_trace[:round_number]==new_trace[:round_number]
            before,old_moves,_after=old_trace[round_number]
            new_moves=dict(new_trace[round_number][1])
            own_before=[list(h) for h in hands]
            for _t,move,_a in old_trace[:round_number]:
                for p,v in move:own_before[p].remove(v)
            for seat,normal in old_moves:
                if new_moves[seat]!=normal:
                    cert=certificate(own_before[seat],before,
                                     old_trace[:round_number],normal,
                                     active_count(players,round_number))
                    assert cert is not None,("uncertified first divergence",
                                             players,seed,seat,round_number)
                    events[cert[0]]+=1
                    if cert[0]=="private_monopoly":
                        u=cert[1]
                        assert all(u not in own_before[p] for p in range(players)
                                   if p!=seat),("private certificate false",seed,seat,u)
                        assert new_moves[seat]==u
                        first.setdefault("first_monopoly",seed)
                    else:
                        first.setdefault("first_too_far",seed)
                    assert not a,("first divergence altered baseline victory",seed)
        if b and not a:first.setdefault("rescue",seed)
        if i<audit:
            for won,trace in ((a,old_trace),(b,new_trace)):
                assert (independent_replay(hands,trace)>10)==won
                for round_number,(_t,moves,_a) in enumerate(trace):
                    expected=tuple(seat for seat,h in enumerate(hands)
                                   if len(h)>round_number)
                    assert tuple(seat for seat,_ in moves)==expected
    r,l,d,h=paired(new,old)
    print("PRIVATE_MONOPOLY_STANDARD",players,start,count,
          "baseline_wins",sum(old),"guard_wins",sum(new),
          "rescues",r,"regressions",l,
          "delta_pp",round(d,6),"half95_pp",round(h,6),
          "first_divergence_events",dict(events),"first_witnesses",first,
          flush=True)
    return old,new,events


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=24)
    args=p.parse_args()
    cohort(args.players,args.start,args.count,args.audit)
