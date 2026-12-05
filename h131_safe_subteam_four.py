"""H131: Formal shield synthesis for FOUR's two-seat public team.

Given a public six-round prefix, find the highest original-deal weighted
victory mass among all SUBSETS of H128's private-hand-type prescriptions
that provably do not sacrifice any H110-winning compatible physical world.
No opponent's actual hand is accessed by the living policy.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from math import prod
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import (
    plan, subtract, compatible, winner, weight_of_world, frozen_h110_four,
)
from h130_public_safety_four import CertifiedFourTeam, certified_public_plan
from last_copy_shield_standard import paired


@lru_cache(maxsize=512)
def safe_subteam_plan(prefix, max_flips=12):
    """(safe common public table or None, diagnostics).

    Diagnostics: (full_flips, tested_masks, worlds, baseline_mass, best_mass,
                  risky_old_winner_worlds, accepted_changes).
    If old-plan expectation is already safe, retain H128's exact plan.
    If it risks an old victory, enumerate subsets of its hand-type flips.
    """
    prefix = tuple(prefix)
    if len(prefix) != 6 or not 1 <= max_flips <= 16:
        raise ValueError("FOUR six-round prefix and 1..16 flip limit required")
    all_or_nothing, (_, _, loss, _gain) = certified_public_plan(prefix)
    candidate, _stats = plan(prefix, 2, "initial")
    if all_or_nothing is not None:
        return (all_or_nothing, (0, 0, 0, 0, 0, 0, 0))
    assert loss > 0
    target = prefix[-1][2]
    baseline = frozen_h110_four()
    flips = tuple((seat, hand) for seat in (0, 1)
                  for hand in sorted(candidate[seat])
                  if len(set(hand)) == 2 and
                  baseline(hand, target, prefix, seat, Random(0)) != candidate[seat][hand])
    if len(flips) > max_flips:
        return (None, (len(flips), 0, 0, 0, 0, loss, 0))
    bit = {value: i for i, value in enumerate(flips)}
    shown = Counter(v for _before, moves, _after in prefix for _seat, v in moves)
    pool = tuple(3 - shown[v] for v in range(1, 11))
    pairs = tuple(h for h in combinations_with_replacement(range(1, 11), 2)
                  if subtract(pool, h) is not None)
    singles = tuple((v,) for v in range(1, 11) if pool[v-1])
    allowed = tuple(tuple(h for h in (pairs if seat < 2 else singles)
                          if compatible(prefix, seat, h, baseline))
                    for seat in range(4))
    worlds = []
    for h0 in allowed[0]:
        l0 = subtract(pool, h0)
        for h1 in allowed[1]:
            l1 = subtract(l0, h1)
            if l1 is None:
                continue
            for h2 in allowed[2]:
                l2 = subtract(l1, h2)
                if l2 is None:
                    continue
                for h3 in allowed[3]:
                    l3 = subtract(l2, h3)
                    if l3 is None or any(l3):
                        continue
                    h = (h0, h1, h2, h3)
                    a = h0.index(baseline(h0, target, prefix, 0, Random(0)))
                    b = h1.index(baseline(h1, target, prefix, 1, Random(0)))
                    wt = weight_of_world(prefix, h, pool, "initial")
                    pay = tuple(winner(target, h0, h1, h2, h3, aa, bb)
                                for aa in h0 for bb in h1)
                    worlds.append((a, b, bit.get((0, h0), -1),
                                   bit.get((1, h1), -1), wt, pay))
    if not worlds:
        raise AssertionError("no compatible physical original worlds")
    original_mass = sum(wt*pay[2*a+b] for a,b,_u,_v,wt,pay in worlds)
    best_mass = original_mass
    best_mask = 0
    checked_masks = 0
    # All binary subsets of the original H128 modifications. Recompute only
    # the two seat indices in each supported world. A world where H110
    # won is an absolute hard constraint.
    for mask in range(1, 1 << len(flips)):
        checked_masks += 1
        success_mass = 0
        for a,b,u,v,wt,pay in worlds:
            aa = a ^ (int(u >= 0 and bool(mask & (1 << u))))
            bb = b ^ (int(v >= 0 and bool(mask & (1 << v))))
            outcome = pay[2*aa+bb]
            if pay[2*a+b] and not outcome:
                break
            success_mass += wt*outcome
        else:
            if success_mass > best_mass:
                best_mass = success_mass
                best_mask = mask
    if best_mask == 0:
        return (None, (len(flips), checked_masks, len(worlds), original_mass,
                       best_mass, loss, 0))
    mapping = {seat: {hand: baseline(hand,target,prefix,seat,Random(0))
                      for hand in candidate[seat]}
               for seat in (0, 1)}
    for i, (seat, hand) in enumerate(flips):
        if best_mask & (1 << i):
            mapping[seat][hand] = candidate[seat][hand]
    assert best_mass >= original_mass
    return (mapping, (len(flips), checked_masks, len(worlds), original_mass,
                      best_mass, loss, best_mask.bit_count()))


@dataclass(frozen=True)
class SafeSubteamFour:
    max_flips: int = 12

    def __post_init__(self):
        if not 1 <= self.max_flips <= 16:
            raise ValueError("max flips must be 1..16")

    def __call__(self, hand, target, history, player, rng):
        old = frozen_h110_four()(hand, target, history, player, rng)
        if len(history) != 6 or player not in (0, 1) or len(hand) != 2:
            return old
        tables, _ = safe_subteam_plan(tuple(history), self.max_flips)
        if tables is None:
            return old
        return tables[player].get(tuple(sorted(hand)), old)


def cohort(start, n, audit=24):
    policies = {
        "h110": frozen_h110_four(),
        "h128": __import__("h128_four_true_prior").CorrectedFourTeam(2),
        "h130": CertifiedFourTeam(),
        "h131_subset": SafeSubteamFour(),
    }
    out = {name: bytearray(n) for name in policies}
    witnesses = {}
    stats = Counter()
    for k in range(n):
        seed = start+k
        original = deal(4, Random(seed))
        traces = {}
        for name, policy in policies.items():
            win, trace = play(original, policy, Random(seed+10_000_000),
                              trace=True, cards_per_turn=1)
            out[name][k] = win
            traces[name] = trace
            if k<audit or name not in ("h110",) and trace != traces["h110"]:
                assert (independent_replay(original, trace)>10)==win
                assert all(tuple(p for p,v in moves)==
                           ((0,1,2,3) if r<7 else (0,1))
                           for r, (_before,moves,_after) in enumerate(trace))
        old = traces["h110"]
        for name in ("h128", "h130", "h131_subset"):
            assert old[:6]==traces[name][:6],(seed,name)
            if out[name][k] and not out["h110"][k]:
                witnesses.setdefault((name,"rescue"),seed)
            if out["h110"][k] and not out[name][k]:
                witnesses.setdefault((name,"regression"),seed)
        assert not(out["h110"][k] and not out["h130"][k])
        assert not(out["h110"][k] and not out["h131_subset"][k])
        if len(old)>6:
            h130table,_ = certified_public_plan(old[:6])
            table, details = safe_subteam_plan(old[:6])
            if h130table is None:
                stats["veto_events"] += 1
                if table is not None:
                    stats["rescued_veto_event"] += 1
                    stats["subset_flips_applied"] += details[-1]
                    witnesses.setdefault(("h131_subset","public_veto_escaped"),seed)
            if k<audit or table is not None and h130table is None:
                left=[list(h) for h in original]
                for _before,moves,_after in old[:6]:
                    for p,v in moves:left[p].remove(v)
                for seat in range(4):
                    assert compatible(old[:6],seat,tuple(sorted(left[seat])),policies["h110"])
    print("H131_SAFE_SUBTEAM",start,n,"wins",{name:sum(v) for name,v in out.items()},
          "stats",dict(stats),"witnesses",{str(k):v for k,v in witnesses.items()},
          flush=True)
    for name in ("h128","h130","h131_subset"):
        print("H131_PAIRED",start,name,paired(out[name],out["h110"]),flush=True)
    return out


if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=24)
    args=p.parse_args()
    cohort(args.start,args.count,args.audit)
