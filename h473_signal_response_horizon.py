"""H473: causally usable two-row obsolete-card signals in STANDARD 4/5/6.

A signal received only immediately before a forced one-card final turn cannot
affect anyone's final card choice. Examine both the previously proposed late
window and the earliest useful shifted window, on fresh original-deck games.

No proposed live signaling: champion sees own hand and public attributable
history only. All private-hand opportunity inspection is offline after play.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

LIMIT = {4: 7, 5: 6, 6: 5}
LATE = {4: 4, 5: 3, 6: 2}  # zero-indexed start of proposed two-row phase
EARLY = {4: 3, 5: 2, 6: 1}  # zero-indexed earlier usable phase
STARTS = {n: (20408000000 + 10000*n, 20408001000 + 10000*n)
          for n in (4, 5, 6)}
GAMES = 300


def response_hand_sizes(n, step):
    """Sizes AFTER the two signal rows, before a third decision."""
    original = (8, 8, 7, 7) if n == 4 else (30//n,)*n
    return tuple(k-(step+2) for k in original)


def possible_choices_after_signal(n, step):
    return tuple(seat for seat, k in enumerate(response_hand_sizes(n, step))
                 if k >= 2)


def independent_advance(target, ranks):
    counts = Counter(ranks)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def offline_order_swap(hands, target, seat, a, b):
    """Check both card orders with FIXED other-seat plays, without live peeks."""
    assert a < b < target
    assert a in hands[seat] and b in hands[seat]
    assert all(len(h) >= 3 for h in hands)
    results = []
    for first, second in ((a, b), (b, a)):
        residual = [list(h) for h in hands]
        t = target
        stages = []
        for send in (first, second):
            moves = [(j, send if j == seat else min(h))
                     for j, h in enumerate(residual)]
            for j, v in moves:
                residual[j].remove(v)
            t = independent_advance(t, [v for _j, v in moves])
            stages.append(t)
        results.append((tuple(stages),
                        tuple(tuple(sorted(h)) for h in residual)))
    assert results[0] == results[1]
    return results[0]


def observe_block(n, start, games=GAMES):
    if n not in STARTS or start not in STARTS[n] or not 2 <= games <= GAMES:
        raise ValueError("use only frozen fresh original development blocks")
    totals = {name: Counter() for name in ("early", "late")}
    witnesses = {name: [] for name in ("early", "late")}
    win_flags = bytearray(games)
    for i in range(games):
        seed = start+i
        original = deal(n, Random(seed))
        expect = (8, 8, 7, 7) if n == 4 else (30//n,)*n
        assert tuple(map(len, original)) == expect
        assert Counter(v for h in original for v in h) == Counter(
            {v: 3 for v in range(1, 11)})
        win, history = play(original, champion_standard(n),
                            Random(seed+10000000), trace=True,
                            cards_per_turn=1)
        assert (independent_replay(original, history)>10) == win
        assert len(history) <= LIMIT[n]
        assert win or len(history) == LIMIT[n]
        assert all(tuple(s for s,_v in moves) == tuple(range(n))
                   for _t, moves, _after in history)
        win_flags[i] = int(win)
        for name, step in (("early", EARLY[n]), ("late", LATE[n])):
            t = totals[name]
            t["games"] += 1
            if len(history) <= step:
                continue
            t["games_reaching_phase"] += 1
            starting_target = history[step][0]
            residual = [list(h) for h in original]
            for _before, moves, _after in history[:step]:
                for seat, card in moves:
                    residual[seat].remove(card)
            assert all(len(h)>=3 for h in residual)
            eligible_in_game = 0
            ten_in_game = 0
            for seat, hand in enumerate(residual):
                old = sorted({v for v in hand if v < starting_target})
                if len(old) < 2:
                    continue
                a, b = old[:2]
                eligible_in_game += 1
                t["eligible_seat_positions"] += 1
                if 10 in hand:
                    ten_in_game += 1
                    t["eligible_holding_ten_positions"] += 1
                ((t1,t2), rest) = offline_order_swap(
                    residual, starting_target, seat, a, b)
                t["fixed_other_completes_two"] += int(t1 <= 10)
                t["fixed_other_reaches_response"] += int(t2 <= 10)
                potential_recipients = possible_choices_after_signal(n,step)
                other_flex = [j for j in potential_recipients if j != seat]
                if other_flex:
                    t["structurally_has_flexible_receiver"] += 1
                if t2 <= 10 and other_flex:
                    t["fixed_other_actionable_positions"] += 1
                if len(history) > step+2:
                    t["champion_reaches_response"] += 1
                    actual_after = [list(h) for h in residual]
                    for _before, moves, _after in history[step:step+2]:
                        for j, value in moves:
                            actual_after[j].remove(value)
                    if any(len(set(actual_after[j]))>=2 for j in other_flex):
                        t["champion_response_with_distinct_receiver"] += 1
                if len(witnesses[name])<3:
                    witnesses[name].append({
                        "seed":seed, "seat":seat, "round":step+1,
                        "start_target":starting_target,"obsolete_pair":[a,b],
                        "retains_ten":bool(10 in rest[seat]),
                        "fixed_other_targets":[t1,t2],
                        "receiver_seats_with_two_cards":other_flex,
                        "baseline_reached_response":len(history)>step+2})
            t["games_with_eligible_sender"] += int(eligible_in_game>0)
            t["games_with_eligible_ten_sender"] += int(ten_in_game>0)
        if i%50==49:
            print("H473_PROGRESS",n,start,i+1,flush=True)
    result = {
        "experiment":"H473","players":n,"start":start,"games":games,
        "champion":{4:"H384",5:"H398",6:"H196"}[n],
        "source_original_30_cards":True,
        "one_card_per_active_seat":True,
        "complete_physical_independent_replay":True,
        "wins":sum(win_flags),
        "win_flags_hex":bytes(win_flags).hex(),
        "response_hand_sizes":{
            name:list(response_hand_sizes(n,step))
            for name,step in (("early",EARLY[n]),("late",LATE[n]))},
        "counts":{name:dict(t) for name,t in totals.items()},
        "witnesses":witnesses,
        "scope":"Fresh paired-seed CHAMPION observations only, NOT a live "
                "communication advantage, not a championship holdout."
    }
    print("H473_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=GAMES)
    args=parser.parse_args()
    observe_block(args.players,args.start,args.games)
