"""H461: prospectively frozen bidirectional target mutex for STANDARD FOUR/FIVE/SIX.

A legal preagreed public nominee can either ADD the current target instead of
an obsolete card or YIELD a target for an obsolete card. Unlike H450/H455,
the yield action addresses duplicate-target collisions explicitly. A separate
monopoly-certified ADD arm is a positive-control safety certificate.

No acting policy receives opponents' hands, future cards, oracle labels, or
post-deal communication. Every trial uses the qualified original champion.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h450_public_filler_bank import public_nominee, paired
from standard_champions import champion_standard

STAGE = {4: 6, 5: 4, 6: 3}
ROUNDS = {4: 7, 5: 6, 6: 5}
STARTS = {4: (20407640000, 20407641000),
          5: (20407650000, 20407651000),
          6: (20407660000, 20407661000)}
GAMES = 300
MODES = ("champion", "add", "yield", "both", "certified_add")


def proposed(players, mode, hand, target, history, seat, incumbent):
    """Select from OWN cards and PUBLIC attributed moves only."""
    if players not in STAGE or mode not in MODES:
        raise ValueError("FOUR/FIVE/SIX named mode required")
    if (mode == "champion" or len(history) != STAGE[players]
            or len(hand) != 2 or incumbent not in hand or target > 10
            or seat != public_nominee(history, target, players)):
        return incumbent
    obsolete = sorted(v for v in hand if v < target)
    if target not in hand or not obsolete:
        return incumbent
    shown = sum(v == target for _t, moves, _after in history
                for _s, v in moves)
    external = 3 - shown - hand.count(target)
    if external < 0:
        raise AssertionError("own hand contradicts original 3-copy deck")
    if incumbent < target:
        if mode in ("add", "both") or (mode == "certified_add" and external == 0):
            return target
    if incumbent == target and external > 0 and mode in ("yield", "both"):
        return obsolete[-1]
    return incumbent


class H461Mutex:
    def __init__(self, players, mode, reference=None):
        if players not in STAGE or mode not in MODES:
            raise ValueError("invalid 4/5/6 standard mode")
        self.players, self.mode = players, mode
        self.reference = champion_standard(players) if reference is None else reference

    def __call__(self, hand, target, history, seat, rng):
        old = self.reference(hand, target, history, seat, rng)
        return proposed(self.players, self.mode, hand, target, history, seat, old)


def cohort(players, start, games=GAMES):
    if (players not in STARTS or start not in STARTS[players]
            or not 2 <= games <= GAMES):
        raise ValueError("must use preregistered untouched development block")
    flags = {name: bytearray(games) for name in MODES}
    changed = {name: bytearray(games) for name in MODES[1:]}
    mechanisms = Counter()
    witnesses = {}
    for k in range(games):
        seed = start + k
        physical = deal(players, Random(seed))
        expected = (8, 8, 7, 7) if players == 4 else (30 // players,) * players
        assert tuple(map(len, physical)) == expected
        assert Counter(x for h in physical for x in h) == Counter(
            {x: 3 for x in range(1, 11)})
        traces = {}
        for name in MODES:
            agent = champion_standard(players) if name == "champion" else H461Mutex(players, name)
            win, history = play(physical, agent, Random(seed + 10000000),
                                trace=True, cards_per_turn=1)
            assert (independent_replay(physical, history) > 10) == win
            assert len(history) <= ROUNDS[players]
            assert win or len(history) == ROUNDS[players]
            for round_index, (_before, moves, _after) in enumerate(history):
                assert tuple(seat for seat, _value in moves) == tuple(range(players))
                assert round_index < ROUNDS[players]
            flags[name][k] = int(win)
            traces[name] = history
        base = traces["champion"]
        for mode in MODES[1:]:
            trial = traces[mode]
            assert base[:STAGE[players]] == trial[:STAGE[players]], (players, seed, mode)
            is_changed = trial != base
            changed[mode][k] = int(is_changed)
            if not is_changed:
                assert flags[mode][k] == flags["champion"][k]
                continue
            assert len(base) > STAGE[players] and len(trial) > STAGE[players]
            original = base[STAGE[players]]
            altered = trial[STAGE[players]]
            assert original[0] == altered[0]
            t = original[0]
            before = dict(original[1])
            after = dict(altered[1])
            seat = public_nominee(base[:STAGE[players]], t, players)
            switched = [s for s in range(players) if before[s] != after[s]]
            assert switched == [seat], (players, seed, mode, switched)
            old, new = before[seat], after[seat]
            direction = "add" if new == t and old < t else "yield"
            assert (direction == "yield" and old == t and new < t) or direction == "add"
            assert mode == "both" or direction == mode or (
                mode == "certified_add" and direction == "add")
            if mode == "certified_add":
                shown = Counter(v for _b, moves, _a in base[:STAGE[players]]
                                for _s, v in moves)
                remain = [list(h) for h in physical]
                for _b, moves, _a in base[:STAGE[players]]:
                    for s, v in moves:
                        remain[s].remove(v)
                assert 3 - shown[t] - remain[seat].count(t) == 0
            prior = sum(v == t for v in before.values())
            post = sum(v == t for v in after.values())
            assert post-prior == (1 if direction == "add" else -1)
            outcome = ("rescue" if flags[mode][k] and not flags["champion"][k]
                       else "regress" if flags["champion"][k] and not flags[mode][k]
                       else "neutral")
            mechanisms[(mode, direction, str(prior)+"_to_"+str(post), outcome)] += 1
            mechanisms[(mode, "changed")] += 1
            witnesses.setdefault(mode + "_" + outcome, seed)
            if players == 4 and mode == "certified_add":
                assert not (flags["champion"][k] and not flags[mode][k])
        if (k+1) % 50 == 0:
            print("H461_PROGRESS", players, start, k+1, flush=True)
    out = {
        "experiment": "H461", "players": players, "start": start, "games": games,
        "physical_original_deck": True, "independently_replayed_all_arms": True,
        "champions": {4:"H384",5:"H398",6:"H196"}[players],
        "wins": {name: sum(flags[name]) for name in MODES},
        "paired": {mode: paired(flags[mode], flags["champion"]) for mode in MODES[1:]},
        "changed": {mode: sum(changed[mode]) for mode in MODES[1:]},
        "mechanisms": {"|".join(k) if isinstance(k,tuple) else k:v
                       for k,v in mechanisms.items()},
        "witnesses": witnesses,
        "flags_hex": {name: bytes(flags[name]).hex() for name in MODES},
        "changed_hex": {name: bytes(changed[name]).hex() for name in MODES[1:]},
        "scope": "FROZEN independent original 4/5/6 development only; "
                 "not an untouched championship holdout; no three-player optimization",
    }
    print("H461_COMPLETE " + json.dumps(out, sort_keys=True), flush=True)
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--players", type=int, choices=(4,5,6), required=True)
    a.add_argument("--start", type=int, required=True)
    a.add_argument("--games", type=int, default=GAMES)
    opts = a.parse_args()
    cohort(opts.players, opts.start, opts.games)
