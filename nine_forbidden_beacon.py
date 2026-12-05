"""Alternative impossible opening symbol: 9 rather than 10, FIVE/SIX STANDARD.

Design-time exhaustive public-action support proves FIVE seat4 and SIX seat3
cannot naturally reveal 9 under the frozen advanced opening. A 9 therefore
encodes a single privately retained 1 without erasure. Unlike the earlier
10 beacon, FIVE seat4 is NOT the public target owner in round two: forcing
every peer to avoid 1 would create a FALSE owner-absence inference. We
therefore exempt the round-two target owner. This weakens the relay's
guarantee but preserves the old decoder's soundness.

All gameplay choices see only own hand and public attributable plays;
the exact corrected Bayesian continuation conditions on this altered policy.
"""
from dataclasses import dataclass
from collections import Counter
from random import Random
import argparse

from game import deal, play
from final_round_reservation import independent_replay
from public_inference import PublicInference, audit_absences
from policy_conditioned_posterior import (
    actual_shield, ConditionedFifth, PolicyConditionedPosterior)
from conditioned_spare_six import ConditionedSpareSix, spare_seats
from fifth_five import fifth_seat
from forbidden_opening_beacon import team as ten_team
from last_copy_shield_standard import paired


def sender_seat(players):
    return {5: 4, 6: 3}[players]


@dataclass(frozen=True)
class NineBeacon:
    reference: object
    players: int
    relay: bool = True

    def __post_init__(self):
        if self.players not in (5, 6):
            raise ValueError("only FIVE/SIX forbidden-9 seats are proved")

    def __call__(self, hand, target, history, player, rng):
        old = self.reference(hand, target, history, player, rng)
        sender = sender_seat(self.players)
        if len(history) == 0 and player == sender:
            if old == 1 and hand.count(1) == 1 and 9 in hand:
                return 9
            return old
        if (self.relay and len(history) == 1 and target == 1
                and dict(history[0][1]).get(sender) == 9):
            if player == sender:
                if hand.count(1) != 1:
                    raise AssertionError("public 9 did not certify a retained one")
                return 1
            # FIVE's target owner on round index 1 is seat 1.
            # If that owner holds 1, their non-1 play would falsely
            # certify target absence under PublicInference.owner_certificate.
            if self.players == 5 and player == 1:
                return old
            if old == 1:
                alternatives = [v for v in hand if v != 1]
                if not alternatives:
                    raise AssertionError("peer cannot avoid one")
                return min(alternatives)
        return old


def arms(players):
    base = actual_shield(players)
    advanced = lambda reference: (
        ConditionedFifth(reference) if players == 5
        else ConditionedSpareSix(reference, "high"))
    return {
        "incumbent": advanced(base),
        "ten_relay": ten_team(players)["beacon_relay"],
        "nine_raw": advanced(NineBeacon(base, players, False)),
        "nine_relay": advanced(NineBeacon(base, players, True)),
    }


def cohort(players, start, count, audit=30):
    if players not in (5, 6) or count < 2:
        raise ValueError("need paired FIVE/SIX development games")
    options = arms(players)
    outcomes = {name: bytearray(count) for name in options}
    stats = Counter()
    witnesses = {}
    cutoff = 30 // players - 2
    for i in range(count):
        seed = start + i
        physical = deal(players, Random(seed))
        transcripts = {}
        for name, policy in options.items():
            won, transcript = play(physical, policy, Random(seed+10_000_000),
                                   trace=True, cards_per_turn=1)
            outcomes[name][i] = won
            transcripts[name] = transcript
            if i < audit:
                assert (independent_replay(physical, transcript)>10) == won
                assert all(tuple(p for p,_ in moves)==tuple(range(players))
                           for _, moves, _ in transcript)
                if players == 5 and name.startswith("nine"):
                    # Audit the four opening rounds where the public
                    # owner certificate governs subsequent choices.
                    # The inherited FifthFive fifth-round optimization
                    # can itself falsify an unused late absence claim.
                    audit_absences(physical, PublicInference(
                        5, "cycle", "owner_certificate", 3), transcript[:4])
            if name.startswith("nine"):
                signal = dict(transcript[0][1])[sender_seat(players)] == 9
                stats[(name, "signals")] += signal
                if signal:
                    assert physical[sender_seat(players)].count(1) == 1
                    if name == "nine_relay" and len(transcript) > 1 and transcript[1][0] == 1:
                        assert dict(transcript[1][1])[sender_seat(players)] == 1
                        if players == 6:
                            assert sum(v == 1 for _, v in transcript[1][1]) == 1
                            assert transcript[1][2] > 1
                            stats[(name,"guaranteed_relays")] += 1
                        else:
                            stats[(name,"collided_relay")] += (
                                sum(v == 1 for _, v in transcript[1][1]) > 1)
            if name.startswith("nine") and (i < audit or
                    transcript[:cutoff] != transcripts["incumbent"][:cutoff]):
                if len(transcript) > cutoff:
                    remaining = [list(h) for h in physical]
                    for _, moves, _ in transcript[:cutoff]:
                        for p,v in moves:
                            remaining[p].remove(v)
                    focal = (fifth_seat(transcript[cutoff-1][2])
                             if players == 5 else spare_seats(transcript[:cutoff])[1])
                    model = PolicyConditionedPosterior(
                        players, policy.reference, remaining[focal],
                        transcript[:cutoff], focal)
                    assert model.supports(tuple(tuple(h) for h in remaining)), (
                        "real world excluded", players, name, seed)
                    stats[(name,"worlds_supported")] += 1
        for name in ("ten_relay", "nine_raw", "nine_relay"):
            if outcomes[name][i] and not outcomes["incumbent"][i]:
                witnesses.setdefault((name,"rescue"),seed)
            if outcomes["incumbent"][i] and not outcomes[name][i]:
                witnesses.setdefault((name,"regression"),seed)
    print("NINE_BEACON_DEVELOPMENT",players,start,count,
          "wins",{name:sum(v) for name,v in outcomes.items()},
          "stats",{str(k):v for k,v in stats.items()},flush=True)
    for name in ("ten_relay","nine_raw","nine_relay"):
        r,l,d,h=paired(outcomes[name],outcomes["incumbent"])
        print("NINE_BEACON_PAIRED",players,start,count,name,
              "rescues",r,"regressions",l,"delta_pp",round(d,5),
              "half95_pp",round(h,5),
              "witnesses",{kind:seed for (arm,kind),seed in witnesses.items()
                           if arm==name},flush=True)
    return outcomes


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=30)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
