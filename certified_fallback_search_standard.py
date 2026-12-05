"""H93: certified-doom recovery as an experimental decision laboratory.

A verified last-copy certificate makes the UNPROTECTED baseline unable to
win that physical game. This allows any legal alternative on that divergence
without losing a previously won baseline game, but DOES NOT guarantee
nonregression relative to another recovery choice such as the H92 champion.

Test deliberately different fallback decision principles on identical deals.
No player sees other private hands; the evaluator separately inspects physical
hands to verify legal plays and source-engine scoring.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal, play
from standard_champions import baseline_standard
from private_monopoly_certificate_standard import (
    certificate, active_count, public_fallback, PrivateMonopolyShield)
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


def choose_recovery(hand, target, history, seat, active, normal, cert, mode):
    """Return a legal card other than certified-fatal normal, using public/private only."""
    options = sorted(set(hand) - {normal})
    if not options:
        return normal
    shown = Counter(v for _t, moves, _a in history for _p, v in moves)
    reason, blocker = cert
    # This matches the original H92 on BOTH kinds of certificate.
    if mode == "h92":
        if reason == "private_monopoly":
            return blocker
        return min(options, key=lambda v:(v < target, abs(v-target),v))
    if mode == "conserve":
        # Counterintuitive: delay progress to retain useful later copies.
        return min(options, key=lambda v:(v >= target, shown[v] < 2,
                                          abs(v-target), v))
    if mode == "scarcity":
        # Spend a PUBLICLY guaranteed unique target card if possible.
        # Other scarce non-target values are only useful if intervening
        # values are simultaneously unique, not guaranteed here.
        return min(options, key=lambda v:(
            v != target or shown[v] != 2,
            not (target <= v < target+active and shown[v] == 2),
            v < target, abs(v-target), v))
    if mode == "release":
        # High-card sacrifice as the opposite extreme to conservation.
        return max(options)
    if mode == "rotation":
        # Rotating number ownership, derived from public round number.
        owner = lambda v: (v-1+len(history))%active
        return min(options, key=lambda v:(
            v < target, owner(v) != seat%active,
            abs(v-target),v))
    if mode == "blocker_first":
        # Always rescue a known private monopoly, otherwise prefer
        # exhausting already obsolete values to sacrificing live ones.
        if reason == "private_monopoly":
            return blocker
        return min(options,key=lambda v:(v>=target, abs(v-target), v))
    raise ValueError(("unknown recovery mode", mode))


@dataclass(frozen=True)
class CertifiedRecovery:
    players: int
    reference: object
    mode: str

    def __post_init__(self):
        if self.players not in (4,5,6):
            raise ValueError("only FOUR/FIVE/SIX STANDARD")
        if self.mode not in ("h92","conserve","scarcity","release",
                             "rotation","blocker_first"):
            raise ValueError("unknown mode")

    def __call__(self, hand, target, history, seat, rng):
        try:
            normal = self.reference(hand, target, history, seat, rng)
        except (AssertionError, ValueError):
            normal = public_fallback(hand, target)
        if normal not in hand:
            raise AssertionError(("reference selected absent card", seat, normal))
        if len(set(hand)) < 2:
            return normal
        cert = certificate(hand, target, history, normal,
                           active_count(self.players,len(history)))
        if cert is None:
            return normal
        return choose_recovery(hand,target,history,seat,
                               active_count(self.players,len(history)),
                               normal,cert,self.mode)


def cohort(players,start,count,audit=32):
    base=baseline_standard(players)
    names=("baseline","h92","conserve","scarcity",
           "release","rotation","blocker_first")
    arms={"baseline":base, "h92":PrivateMonopolyShield(players,base)}
    for mode in names[2:]:
        arms[mode]=CertifiedRecovery(players,base,mode)
    outcomes={name:bytearray(count) for name in names}
    witnesses={}
    changes=Counter()
    for i in range(count):
        seed=start+i
        hands=deal(players,Random(seed))
        traces={}
        for name in names:
            won,hist=play(hands,arms[name],Random(seed+10_000_000),
                          trace=True,cards_per_turn=1)
            outcomes[name][i]=won
            traces[name]=hist
            if i<audit:
                assert (independent_replay(hands,hist)>10)==won,(name,seed)
                for r,(_before,moves,_after) in enumerate(hist):
                    assert tuple(p for p,_v in moves)==tuple(
                        p for p,h in enumerate(hands) if r<len(h))
        # H92 and the new copied implementation must agree exactly.
        cloned=CertifiedRecovery(players,base,"h92")
        if i<audit:
            clon_won, clon_hist=play(hands,cloned,Random(seed+10_000_000),
                                     trace=True,cards_per_turn=1)
            assert clon_won==outcomes["h92"][i] and clon_hist==traces["h92"]
        for name in names[1:]:
            # First divergence from unprotected baseline is certified
            # fatal, so the new continuation cannot lose a BASELINE win.
            assert not outcomes["baseline"][i] or outcomes[name][i],(
                "certificate nonregression failed",players,seed,name)
            if traces[name]!=traces["baseline"]:
                changes[name]+=1
            if outcomes[name][i] and not outcomes["h92"][i]:
                witnesses.setdefault((name,"rescue_vs_h92"),seed)
            if outcomes["h92"][i] and not outcomes[name][i]:
                witnesses.setdefault((name,"regression_vs_h92"),seed)
    print("CERTIFIED_RECOVERY",players,start,count,
          "wins",{n:sum(outcomes[n]) for n in names},
          "changes",dict(changes),"first_witnesses",witnesses,flush=True)
    for name in names[2:]:
        r,l,d,h=paired(outcomes[name],outcomes["h92"])
        print("CERTIFIED_RECOVERY_PAIRED",players,start,count,
              name,"vs h92","rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return outcomes


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=32)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
