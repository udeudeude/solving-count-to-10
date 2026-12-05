"""H94: private/public pigeonhole collision certificate for STANDARD.

An irreplaceable proposed future v may be uncountable this round even if
every needed lower value has copies outside this player's hand and there
are enough active seats. The OTHER players must also fill every spare seat
with a card outside the set of required numbers, or force a collision.

The certificate uses only own unplayed hand, attributed public plays, and
known active seat count. It never inspects the actual opposing hands.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from private_monopoly_certificate_standard import active_count, public_fallback
from standard_champions import champion_standard
from last_copy_shield_standard import paired


def crowding_certificate(hand, target, history, normal, active):
    """Return (needed_values, spare_other_seats, outside_other_cards) or None.

    Restrict to genuinely additional pigeonhole obstructions, rather than
    H92's already-covered too-distant or private-monopolized prerequisites.
    """
    shown=Counter(v for _t,moves,_a in history for _p,v in moves)
    owned=Counter(hand)
    if normal not in hand or normal<target or shown[normal]!=2:
        return None
    needed=tuple(range(target,normal))
    k=len(needed)
    if k>=active:
        return None
    remaining_other={v:3-shown[v]-owned[v] for v in range(1,11)}
    if any(qty<0 for qty in remaining_other.values()):
        raise AssertionError("impossible public/private physical inventory")
    # H92 already protects the final v if some prerequisite is exclusively
    # held privately by the acting player.
    if any(remaining_other[u]==0 for u in needed):
        return None
    spares=active-1-k
    if spares<=0:
        return None
    outside=sum(qty for v,qty in remaining_other.items()
                if v not in needed and v!=normal)
    if outside>=spares:
        return None
    return needed, spares, outside


@dataclass(frozen=True)
class PigeonholeShield:
    players:int
    reference:object

    def __post_init__(self):
        if self.players not in (4,5,6):
            raise ValueError("4/5/6 STANDARD only")

    def __call__(self,hand,target,history,seat,rng):
        try:
            normal=self.reference(hand,target,history,seat,rng)
        except (AssertionError,ValueError):
            normal=public_fallback(hand,target)
        if normal not in hand:
            raise AssertionError(("reference chose absent card",seat,normal))
        if len(set(hand))<2:
            return normal
        cert=crowding_certificate(hand,target,history,normal,
                                  active_count(self.players,len(history)))
        if cert is None:
            return normal
        # Save the irreplaceable v for a later round, first discarding an
        # obsolete card if possible. No guarantee that rescue is possible.
        options=sorted(set(hand)-{normal})
        return min(options,key=lambda v:(v>=target,abs(v-target),v))


def cohort(players,start,count,audit=36):
    baseline=champion_standard(players)
    guard=PigeonholeShield(players,baseline)
    old,new=bytearray(count),bytearray(count)
    first={}
    events=Counter()
    for i in range(count):
        seed=start+i
        physical=deal(players,Random(seed))
        a,t_old=play(physical,baseline,Random(seed+10_000_000),
                     trace=True,cards_per_turn=1)
        b,t_new=play(physical,guard,Random(seed+10_000_000),
                     trace=True,cards_per_turn=1)
        old[i],new[i]=a,b
        assert not(a and not b),("crowding proof counterexample",players,seed)
        if t_old!=t_new:
            first.setdefault("altered",seed)
            pos=next(k for k,(x,y) in enumerate(zip(t_old,t_new)) if x!=y)
            assert t_old[:pos]==t_new[:pos]
            old_round=t_old[pos]
            remaining=[list(h) for h in physical]
            for _t,moves,_after in t_old[:pos]:
                for seat,value in moves:
                    remaining[seat].remove(value)
            changed=0
            for seat,normal in old_round[1]:
                alternative=dict(t_new[pos][1])[seat]
                if alternative==normal:
                    continue
                cert=crowding_certificate(remaining[seat],old_round[0],
                                          t_old[:pos],normal,
                                          active_count(players,pos))
                assert cert is not None,(players,seed,pos,seat,normal)
                needed,spares,outside=cert
                assert outside<spares and all(
                    3-sum(v==u for _t,moves,_a in t_old[:pos]
                          for _seat,v in moves)
                    -remaining[seat].count(u)>0 for u in needed)
                changed+=1
                events["first_divergence_certificates"]+=1
                first.setdefault("certificate",seed)
            assert changed and not a,("original champion win changed",seed)
            events["changed_deals"]+=1
        if b and not a:
            first.setdefault("rescue",seed)
        if i<audit:
            for won,trace in ((a,t_old),(b,t_new)):
                assert (independent_replay(physical,trace)>10)==won
                for round_number,(_t,moves,_a) in enumerate(trace):
                    expected=tuple(seat for seat,h in enumerate(physical)
                                   if round_number<len(h))
                    assert tuple(seat for seat,_ in moves)==expected
    r,l,d,h=paired(new,old)
    print("PIGEONHOLE_STANDARD",players,start,count,
          "champion_wins",sum(old),"guard_wins",sum(new),
          "rescues",r,"regressions",l,
          "delta_pp",round(d,6),"half95_pp",round(h,6),
          "events",dict(events),"first",first,flush=True)
    return old,new,events


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=36)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
