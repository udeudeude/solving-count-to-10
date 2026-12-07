"""H238 mathematically certified last-target exchange for 4/5/6 STANDARD.

A final copy of the current target may safely trade timing with an obsolete
card in its same owner's last two turns. This changes ZERO public decisions
before the penultimate round; all Bayesian posterior conditions are intact.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h237_terminal_predecessor import CUT, SIZES
from standard_champions import champion_standard

STARTS = {4: (1701400000, 1702400000),
          5: (1701500000, 1702500000),
          6: (1701600000, 1702600000)}
COUNT = {4: 600, 5: 600, 6: 400}


def certified_exchange(players, hand, target, public, seat, usual):
    """Return a physical action using only the acting private hand and public.

    Soundness requires FINAL COPY of target, an obsolete alternative, and
    exactly two active turns remaining for this actor.
    """
    if players not in CUT:
        raise ValueError("H238 is 4/5/6 STANDARD only")
    if usual not in hand:
        raise ValueError("reference played an unheld card")
    if (len(public) != CUT[players] or len(hand) != 2 or
            len(set(hand)) != 2 or target not in hand or usual >= target):
        return usual
    shown = Counter(v for _t, moves, _a in public for _p,v in moves)
    return target if shown[target] == 2 else usual


@dataclass(frozen=True)
class H238CertifiedExchange:
    players: int
    base: object

    def __post_init__(self):
        if self.players not in CUT:
            raise ValueError("H238 STANDARD 4/5/6 only")

    def __call__(self, hand, target, public, seat, rng):
        old = self.base(hand, target, public, seat, rng)
        return certified_exchange(self.players, hand, target, public, seat, old)


def matched_exact_p(r, l):
    n = r + l
    return min(1.0, 2 * sum(comb(n, j) for j in
                           range(min(r, l)+1)) / (2 ** n)) if n else 1.0


def cohort(players, start, count=None, audit=10):
    if players not in COUNT or start not in STARTS[players]:
        raise ValueError("unregistered H238 original physical cohort")
    count = COUNT[players] if count is None else count
    if not 2 <= count <= COUNT[players] or not 0 <= audit <= count:
        raise ValueError("invalid cohort size/audit")
    original = champion_standard(players)
    candidate = H238CertifiedExchange(players, original)
    old, new = bytearray(count), bytearray(count)
    changed_deals = changed_actions = 0
    witnesses = {}
    for i in range(count):
        seed = start + i
        hands = deal(players, Random(seed))
        if tuple(map(len, hands)) != SIZES[players]:
            raise AssertionError("nonphysical deal size")
        a, trace_a = play(hands, original, Random(seed + 10000000),
                          trace=True, cards_per_turn=1)
        b, trace_b = play(hands, candidate, Random(seed + 10000000),
                          trace=True, cards_per_turn=1)
        old[i], new[i] = int(a), int(b)
        if a and not b:
            raise AssertionError(("H238 pointwise non-regression violated",
                                  players, seed))
        if trace_a[:CUT[players]] != trace_b[:CUT[players]]:
            raise AssertionError(("changed prior Bayesian opening",players,seed))
        for trace, win in ((trace_a, a), (trace_b, b)):
            if i < audit or trace_a != trace_b:
                if (independent_replay(hands, trace) > 10) != win:
                    raise AssertionError(("independent physical replay", players, seed))
            for r, (_before,moves,_after) in enumerate(trace):
                expected = tuple(s for s,size in enumerate(SIZES[players]) if size>r)
                if tuple(s for s,_v in moves) != expected:
                    raise AssertionError(("invalid simultaneous active seats",seed,r))
        if trace_a != trace_b:
            changed_deals += 1
            witnesses.setdefault("first_changed", seed)
            if len(trace_a) <= CUT[players] or len(trace_b) <= CUT[players]:
                raise AssertionError(("unreachable penultimate change",seed))
            before_a, moves_a, _after_a = trace_a[CUT[players]]
            before_b, moves_b, _after_b = trace_b[CUT[players]]
            if before_a != before_b:
                raise AssertionError(("different unchanged preterminal target",seed))
            old_moves, new_moves = dict(moves_a), dict(moves_b)
            diff = [s for s in old_moves if old_moves[s] != new_moves[s]]
            if len(diff) != 1:
                raise AssertionError(("last target physically monopolized",seed,diff))
            seat = diff[0]
            shown = Counter(v for _t,moves,_a in trace_a[:CUT[players]]
                            for _seat,v in moves)
            remain = list(hands[seat])
            for _t,moves,_a in trace_a[:CUT[players]]:
                for p, v in moves:
                    if p == seat:
                        remain.remove(v)
            if not (shown[before_a] == 2 and len(remain) == 2 and
                    set(remain) == {before_a, old_moves[seat]} and
                    old_moves[seat] < before_a and
                    new_moves[seat] == before_a):
                raise AssertionError(("invalid exact last-copy certificate",
                                      players,seed,seat,remain))
            changed_actions += 1
        if b and not a:
            witnesses.setdefault("first_actual_rescue", seed)
        if (i+1)%100 == 0:
            print("H238_PROGRESS",players,start,i+1,
                  "old",sum(old),"new",sum(new),flush=True)
    r = sum(int(b and not a) for a,b in zip(old,new))
    l = sum(int(a and not b) for a,b in zip(old,new))
    if l != 0 or r != sum(new) - sum(old):
        raise AssertionError("H238 pointwise proof contradicted")
    print("H238_COMPLETE",players,start,count,"actual_wins",
          {"champion":sum(old),"certified":sum(new)},
          "rescues",r,"regressions",l,"delta_pp",round(100*(r-l)/count,7),
          "exact_p",matched_exact_p(r,l),"changed_deals",changed_deals,
          "changed_actions",changed_actions,"witnesses",witnesses,flush=True)
    return old,new


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",nargs="?",type=int)
    x=p.parse_args()
    cohort(x.players,x.start,x.count)
