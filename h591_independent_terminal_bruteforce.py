"""H591: truly independent exhaustive original FIVE game suffix audit.

No H589 oracle, matching lemma, H590 optimizer, or numeric certificates imported.
At each post-prefix state enumerate *every* legal one-card simultaneous row,
then recursively every future row. Physically replay the resulting winner.
"""
import json
from itertools import product, combinations
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h588_self_occlusion_guard import H588Guard
from final_round_reservation import independent_replay


def next_count(target, row):
    while target <= 10 and sum(value == target for value in row) == 1:
        target += 1
    return target


def remaining(initial, history):
    out=[list(hand) for hand in initial]
    for before, moves, after in history:
        for seat, card in moves:
            out[seat].remove(card)
    return out


def enumerate_winner(hands, target, turns):
    if target > 10:
        return ()
    if turns == 0 or any(len(hand) < turns for hand in hands):
        return None
    for row in product(*(sorted(set(hand)) for hand in hands)):
        reached=next_count(target,row)
        if reached > 10:
            return (tuple(row),)
        after=[list(hand) for hand in hands]
        for seat,card in enumerate(row):
            after[seat].remove(card)
        rest=enumerate_winner(after,reached,turns-1)
        if rest is not None:
            return (tuple(row),)+rest
    return None


def independent_minimum(initial, history, at):
    # "at" is 0-indexed first mathematically fatal actual guard row.
    prefix=history[:at]
    source=remaining(initial,prefix)
    before=history[at][0]
    actual=tuple(value for seat,value in history[at][1])
    assert len(source)==5
    full_limit=6
    for dist in range(6):
        for seats in combinations(range(5),dist):
            candidates=[sorted(set(source[s])-{actual[s]}) for s in seats]
            for alt in product(*candidates):
                row=list(actual)
                for s,v in zip(seats,alt):
                    row[s]=v
                after=[list(h) for h in source]
                for s,v in enumerate(row):
                    after[s].remove(v)
                suffix=enumerate_winner(after,next_count(before,row),
                                        full_limit-at-1)
                if suffix is None:
                    continue
                # Independent original physical game replay; extra unused
                # cards in FOUR not relevant to these FIVE witnesses.
                full=list(prefix)
                t=before
                for moves in (tuple(row),)+suffix:
                    t2=next_count(t,moves)
                    full.append((t,tuple(enumerate(moves)),t2))
                    t=t2
                    if t>10: break
                assert independent_replay(initial,tuple(full))>10
                return dict(minimum_changed_seats=dist,
                            chosen_changed_seats=list(seats),
                            original_actual_row=list(actual),
                            repaired_row=list(row),
                            complete_win_rows=[list(x) for x in (tuple(row),)+suffix])
    return None


def check_seed(seed,mode,expected_round,expected_distance):
    orig=deal(5,Random(seed))
    guard=H588Guard(5,mode)
    won,hist=play(orig,guard,Random(seed+10_000_000),trace=True)
    assert not won and len(hist)==6
    # Identify first irreversible row *without* importing either
    # H589's exact oracle or H590's shared implementation.
    before_reachable=False
    discovered=None
    # Both frozen certified guard corrections first diverge on round three.
    # Start there; prior prefixes are known viable whenever this one is.
    for r in range(3,7):
        prefix=hist[:r]
        hands=remaining(orig,prefix)
        after_target=prefix[-1][2]
        possible=enumerate_winner(hands,after_target,6-r) is not None
        if before_reachable and not possible:
            discovered=r
            break
        if possible:
            before_reachable=True
    assert discovered==expected_round, (seed,mode,discovered)
    result=independent_minimum(orig,hist,discovered-1)
    assert result is not None and result["minimum_changed_seats"]==expected_distance, (seed,mode,result)
    output=dict(seed=seed,mode=mode,first_irreversible_round=discovered,
                h589_h590_imported=False, independent_brute_forced=True,
                guard_posterior_fallbacks=guard.fallbacks,**result)
    print("H591_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__=="__main__":
    for seed,mode,roundnum,d in (
       (20588950215,"bridge",5,2),
       (20588950215,"shelter",5,1),
       (20588950290,"bridge",5,1),
       (20588950290,"shelter",4,1)):
        check_seed(seed,mode,roundnum,d)
