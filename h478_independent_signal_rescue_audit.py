"""H478: independent original-dealer, terminal, sender-signature mirror of H477.

The only common live component is the existing qualified 4/5/6 champion
policy and game.play. Never shows any other player's cards to live policies.
Reconstructs hands and every counterfactual strictly AFTER complete play.
Does not import H477, H475 or H476 evaluators, decoders, counters or flags.
"""
import argparse
import copy
import json
from collections import Counter
from random import Random

from game import play
from standard_champions import champion_standard

PHASE = {4: 6, 5: 4, 6: 3}
SEEDS = {n: (20408200000 + 10000*n, 20408201000 + 10000*n)
         for n in (4, 5, 6)}
LIMIT = {4: 7, 5: 6, 6: 5}
LABELS = ("eligible_other_sender", "eligible_fixed_seat0",
          "incumbent_two_obsolete_signature")


def physical_dealer(n, seed):
    cards = list(range(1, 11))*3
    # Deal from the physical multiset; identical-valued copies remain distinct
    # in the random permutation. Matches the original shuffle ordering.
    cards = [v for v in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(cards)
    hands = [cards[seat::n] for seat in range(n)]
    assert Counter(v for h in hands for v in h) == Counter({v:3 for v in range(1,11)})
    assert tuple(map(len,hands)) == ((8,8,7,7) if n==4 else (30//n,)*n)
    return hands


def update(target, plays):
    freq = Counter(plays)
    while target <= 10 and freq[target] == 1:
        target += 1
    return target


def after_prefix(initial, trace, count):
    remaining = [list(hand) for hand in initial]
    for before, row, after in trace[:count]:
        for seat, value in row:
            assert value in remaining[seat]
            remaining[seat].remove(value)
    return remaining


def check_physical(initial, trace, n, won):
    remaining = [list(h) for h in initial]
    t = 1
    assert len(trace) <= LIMIT[n]
    for before, row, after in trace:
        assert before == t <= 10
        assert len(row) == n
        assert tuple(j for j, v in row) == tuple(range(n))
        values = []
        for seat, v in row:
            assert v in remaining[seat]
            remaining[seat].remove(v)
            values.append(v)
        t = update(t, values)
        assert after == t
    assert (t > 10) == won
    if not won:
        assert len(trace) == LIMIT[n]
        assert tuple(map(len,remaining)) == ((1,1,0,0) if n==4 else (0,)*n)
    return True


def independent_terminal(n, target, hands, first):
    assert len(hands) == len(first) == n
    remainder = [list(h) for h in hands]
    for seat, value in enumerate(first):
        assert value in remainder[seat]
        remainder[seat].remove(value)
    t = update(target, first)
    if t > 10:
        return True
    if n == 4:
        # The two unused long-seat cards MUST NOT be played.
        assert tuple(map(len,remainder)) == (1,1,0,0)
        return False
    assert all(len(h)==1 for h in remainder)
    return update(t, [h[0] for h in remainder]) > 10


def source_mirror(n, start, games=300):
    if n not in SEEDS or start not in SEEDS[n] or not 1 <= games <= 300:
        raise ValueError("original frozen H477 development cohorts only")
    counts = Counter()
    winner = bytearray(games)
    rescuable = bytearray(games)
    chances = {key:bytearray(games) for key in LABELS}
    witnesses = {}
    for k in range(games):
        seed = start+k
        hands = physical_dealer(n,seed)
        won, rows = play(hands,champion_standard(n),Random(seed+10000000),
                         trace=True,cards_per_turn=1)
        check_physical(hands,rows,n,won)
        counts["games"] += 1
        counts["champion_wins"] += int(won)
        winner[k] = int(won)
        response = PHASE[n]
        if won or len(rows) <= response:
            continue
        remaining = after_prefix(hands,rows,response)
        actual = tuple(v for seat,v in rows[response][1])
        target = rows[response][0]
        assert not independent_terminal(n,target,remaining,actual)
        alternative_seats = set()
        for seat in range(n):
            for card in sorted(set(remaining[seat])):
                if card == actual[seat]:
                    continue
                edited = list(actual)
                edited[seat] = card
                if independent_terminal(n,target,remaining,edited):
                    alternative_seats.add(seat)
        if not alternative_seats:
            continue
        rescuable[k] = 1
        counts["one_seat_rescuable_losses"] += 1
        recipients = tuple(sorted(alternative_seats))
        counts["possible_rescuer_seats_total"] += len(recipients)
        first_signal_row = response-2
        start_target = rows[first_signal_row][0]
        initial_signal_hands = after_prefix(hands,rows,first_signal_row)
        available = tuple(j for j,h in enumerate(initial_signal_hands)
                          if len(set(v for v in h if v < start_target)) >= 2)
        observed1 = dict(rows[first_signal_row][1])
        observed2 = dict(rows[first_signal_row+1][1])
        certified = tuple(j for j in range(n)
                          if 0 < observed1[j] < start_target
                          and 0 < observed2[j] < start_target
                          and observed1[j] != observed2[j])
        assert set(certified).issubset(available)
        senders = tuple(j for j in available if any(j != r for r in recipients))
        free_senders = tuple(j for j in certified
                             if any(j != r for r in recipients))
        features = {
            "eligible_other_sender": bool(senders),
            "eligible_fixed_seat0": 0 in senders,
            "incumbent_two_obsolete_signature": bool(free_senders),
        }
        for label in LABELS:
            counts[label] += int(features[label])
            chances[label][k] = int(features[label])
        if len(witnesses) < 8:
            witnesses[str(seed)] = {
                "one_flip": True,
                "recipients": list(recipients),
                "eligible_other_sender": features["eligible_other_sender"],
                "eligible_fixed_seat0": features["eligible_fixed_seat0"],
                "incumbent_two_obsolete_signature": features[
                    "incumbent_two_obsolete_signature"],
                "all_eligible": list(available),
                "all_incumbent_signatures": list(certified),
                "other_sender_seats": list(senders),
                "signature_sender_seats": list(free_senders),
            }
    return {
        "players": n,"start":start,"games":games,
        "counts":dict(counts),
        "champion_flags_hex":winner.hex(),
        "one_flip_loss_flags_hex":rescuable.hex(),
        "opportunity_flags_hex":{key:data.hex() for key,data in chances.items()},
        "witnesses":witnesses,
    }


def exact_compare(expected,mirrored,source_h475=None):
    assert expected["experiment"] == "H477"
    assert expected["original_physical_replay"] is True
    for key in ("players","start","games","counts","champion_flags_hex",
                "one_flip_loss_flags_hex","opportunity_flags_hex","witnesses"):
        assert expected[key] == mirrored[key],("H477 independently differs",key)
    n = expected["games"]
    winners = bytes.fromhex(mirrored["champion_flags_hex"])
    rescues = bytes.fromhex(mirrored["one_flip_loss_flags_hex"])
    assert len(winners) == len(rescues) == n
    assert all(w in (0,1) and r in (0,1) and not(w and r)
               for w,r in zip(winners,rescues))
    for key in LABELS:
        f = bytes.fromhex(mirrored["opportunity_flags_hex"][key])
        assert len(f) == n
        assert all(f[k] <= rescues[k] for k in range(n))
    if source_h475 is not None:
        assert source_h475["players"] == expected["players"]
        assert source_h475["start"] == expected["start"]
        original_winners = bytes.fromhex(source_h475["flags_hex"]["champion"])
        original_one = bytes.fromhex(source_h475["flags_hex"]["one_flip"])
        assert winners == original_winners
        assert rescues == bytes(int(b and not a)
                                for a,b in zip(original_winners,original_one))
    return True


def run_archive(h478_path,h476_path,players=None,start=None):
    with open(h478_path,encoding="utf-8") as file:
        archive = json.load(file)
    with open(h476_path,encoding="utf-8") as file:
        old = json.load(file)
    assert archive["source_experiment"] == "H477"
    assert archive["source_workflow_run"] == 48728769465
    records = archive["source_job_results"]
    assert len(records) == 6
    assert {(v["players"],v["start"]) for v in records} == {
        (n,s) for n in (4,5,6) for s in SEEDS[n]}
    for expected in records:
        n = expected["players"]
        s = expected["start"]
        if players is not None and n != players: continue
        if start is not None and s != start: continue
        previous = [x for x in old["source_job_results"]
                    if x["players"]==n and x["start"]==s]
        assert len(previous) == 1
        mirrored = source_mirror(n,s,expected["games"])
        exact_compare(expected,mirrored,previous[0])
        print("H478_INDEPENDENT_PASS",n,s,json.dumps(mirrored["counts"],
                                                       sort_keys=True),flush=True)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--archive",default="H478_CAPTURED_H477_ORIGINAL_RECORDS.json")
    parser.add_argument("--h475-archive",default="H476_CAPTURED_H475_ORIGINAL_RECORDS.json")
    parser.add_argument("--players",type=int,choices=(4,5,6))
    parser.add_argument("--start",type=int)
    opts=parser.parse_args()
    run_archive(opts.archive,opts.h475_archive,opts.players,opts.start)
