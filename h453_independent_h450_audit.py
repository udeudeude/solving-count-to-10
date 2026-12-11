"""H453: independent audit of archived H450 ORIGINAL physical results.

This auditor does not call game.deal, game.play, final_round_reservation,
the H450 cohort driver, or the H450 paired summary. It independently shuffles,
deals, enforces simultaneous original one-card play, computes each target
from singleton cards, and compares each actual game to literal archive bytes.
Only the live policy under audit is imported from H450.
"""
import argparse
from collections import Counter
import copy
import json
from math import comb
from pathlib import Path
from random import Random

from h450_public_filler_bank import H450Scarcity
from standard_champions import champion_standard

ARCHIVE = Path(__file__).with_name("H453_CAPTURED_H450_ORIGINAL_RECORDS.json")
STAGES = {4: 6, 5: 4, 6: 3}
ROUNDS = {4: 7, 5: 6, 6: 5}
STARTS = {4: (20407140000, 20407141000),
          5: (20407150000, 20407151000),
          6: (20407160000, 20407161000)}
FIELDS = ("champion", "nominee", "broadcast",
          "nominee_changed", "broadcast_changed")


def archive_blocks():
    root = json.loads(ARCHIVE.read_text())
    assert root["source_run_id"] == 48672392781
    assert root["source_commit"] == "f9c3263bc5a2f4fb7837c11610bac4370a5d396c"
    assert len(root["blocks"]) == 6
    return root["blocks"]


def count_discordant(new, old):
    assert len(new) == len(old)
    rescue = sum(x == 1 and y == 0 for x, y in zip(new, old))
    regress = sum(x == 0 and y == 1 for x, y in zip(new, old))
    d = rescue + regress
    p = min(1.0, sum(comb(d, i) for i in range(0, min(rescue, regress)+1))
            * 2.0 / (1 << d)) if d else 1.0
    return dict(rescues=rescue, regressions=regress, net=rescue-regress,
                discordant=d, exact_two_sided_p=p)


def validate(block):
    n, start, games = block["players"], block["start"], block["games"]
    assert n in STARTS and start in STARTS[n] and games == 300
    assert block["original_physical_deck"] is True
    assert block["all_complete_games_independently_replayed"] is True
    flags = {}
    for field in FIELDS:
        raw = block["flags_hex"][field]
        assert len(raw) == 2*games and raw == raw.lower()
        xs = list(bytes.fromhex(raw))
        assert len(xs) == games and all(x in (0, 1) for x in xs)
        flags[field] = xs
    for mode in ("champion", "nominee", "broadcast"):
        assert sum(flags[mode]) == block["wins"][mode]
    for mode in ("nominee", "broadcast"):
        t = count_discordant(flags[mode], flags["champion"])
        recorded = block["paired"][mode]
        for k in ("rescues", "regressions", "net", "discordant"):
            assert t[k] == recorded[k], (n, start, mode, k)
        assert abs(t["exact_two_sided_p"] - recorded["exact_two_sided_p"]) < 1e-14
        assert sum(flags[mode+"_changed"]) == block["diagnostic"][mode+"_changed"]
        for a, b, c in zip(flags[mode], flags["champion"],
                           flags[mode+"_changed"]):
            if a != b:
                assert c == 1
    return flags


def independent_deal(n, seed):
    deck = [rank for rank in range(1, 11) for _ in (0, 1, 2)]
    Random(seed).shuffle(deck)
    hands = [deck[seat::n] for seat in range(n)]
    assert Counter(v for h in hands for v in h) == Counter({v: 3 for v in range(1,11)})
    assert tuple(map(len, hands)) == ((8,8,7,7) if n == 4 else (30//n,)*n)
    return hands


def independent_game(original, strategy, seed):
    n = len(original)
    target, history = 1, []
    hands = [list(h) for h in original]
    rng = Random(seed+10000000)
    for round_index in range(ROUNDS[n]):
        if target > 10:
            break
        choices = []
        for seat in range(n):
            assert len(hands[seat]) > 0
            rank = strategy(tuple(hands[seat]), target, tuple(history), seat, rng)
            assert type(rank) is int and rank in hands[seat], (seed, seat, rank)
            choices.append((seat, rank))
        # Strict simultaneity: all actions have been chosen before removal.
        for seat, rank in choices:
            hands[seat].remove(rank)
        mult = Counter(rank for _, rank in choices)
        old = target
        while target <= 10 and mult[target] == 1:
            target += 1
        history.append((old, tuple(choices), target))
    assert target > 10 or len(history) == ROUNDS[n]
    assert len(history) <= ROUNDS[n]
    if n == 4 and target <= 10:
        assert tuple(map(len, hands)) == (1,1,0,0)
    return int(target > 10), tuple(history)


def mirror(block):
    flags = validate(block)
    n, start = block["players"], block["start"]
    class_counts = Counter()
    first_discrepancy = {}
    for i in range(300):
        seed = start + i
        original = independent_deal(n, seed)
        agents = {"champion": champion_standard(n),
                  "nominee": H450Scarcity(n, "nominee"),
                  "broadcast": H450Scarcity(n, "broadcast")}
        actual = {}
        for name in ("champion","nominee","broadcast"):
            actual[name] = independent_game(original, agents[name], seed)
            assert flags[name][i] == actual[name][0], (seed, name, "winner mismatch")
        reference = actual["champion"][1]
        for name in ("nominee", "broadcast"):
            other = actual[name][1]
            did_change = int(other != reference)
            assert flags[name+"_changed"][i] == did_change, (seed, name, "trace changed mismatch")
            assert other[:STAGES[n]] == reference[:STAGES[n]], (seed, name, "illegal early deviation")
            if not did_change:
                continue
            class_counts[name+"_deals_changed"] += 1
            target = reference[STAGES[n]][0]
            orig = dict(reference[STAGES[n]][1])
            new = dict(other[STAGES[n]][1])
            for seat in range(n):
                if orig[seat] == new[seat]:
                    continue
                assert new[seat] == target
                if orig[seat] < target:
                    class_counts[name+"_obsolete_replacements"] += 1
                elif orig[seat] > target:
                    class_counts[name+"_future_rank_replacements"] += 1
                    first_discrepancy.setdefault(name+"_future_rank_seed", seed)
                else:
                    raise AssertionError("impossible target replacement")
    for mode in ("nominee", "broadcast"):
        assert class_counts[mode+"_deals_changed"] == block["diagnostic"][mode+"_changed"]
    return {"players": n, "start": start, "games": 300,
            "physical_replay": "PASS", "action_types": dict(class_counts),
            "witnesses": first_discrepancy}


def skeptical():
    blocks = archive_blocks()
    assert {(b["players"],b["start"]) for b in blocks} == {
        (n,s) for n, starts in STARTS.items() for s in starts}
    for b in blocks:
        validate(b)
        for key, mutation in (
            ("winner-byte", lambda c: c["flags_hex"].__setitem__(
                "champion", "02"+c["flags_hex"]["champion"][2:])),
            ("declared-wins", lambda c: c["wins"].__setitem__(
                "champion", c["wins"]["champion"] + 1)),
            ("fabricated-changed", lambda c: c["diagnostic"].__setitem__(
                "nominee_changed", 301)),
            ("forged-p", lambda c: c["paired"]["broadcast"].__setitem__(
                "exact_two_sided_p", -1.0)),
        ):
            broken = copy.deepcopy(b)
            mutation(broken)
            try:
                validate(broken)
            except (AssertionError, ValueError):
                pass
            else:
                raise AssertionError("failed to reject deliberate "+key+" corruption")
    print("H453_ARCHIVE_AND_TAMPER_PASS 6 cohorts 1800 paired original flags", flush=True)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--audit-all", action="store_true")
    a.add_argument("--players", type=int, choices=(4,5,6))
    a.add_argument("--start", type=int)
    x = a.parse_args()
    skeptical()
    if not x.audit_all:
        block = next(b for b in archive_blocks()
                     if b["players"] == x.players and b["start"] == x.start)
        print("H453_PHYSICAL " + json.dumps(mirror(block), sort_keys=True), flush=True)
