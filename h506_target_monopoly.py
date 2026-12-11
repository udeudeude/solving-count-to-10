"""H506: private current-target monopoly intervention, original 4/5/6 STANDARD.

A legal player owns *all* unplayed copies of the current target exactly when
publicly played copies plus their own hand copies total three. If they do NOT
play that target, the round cannot count it. This script tests whether spending
one now, rather than following the qualified champion, improves *game* wins.
No player observes another player's unplayed cards. No discussion after deal.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal, play, lowest_useful
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import replay

PHASE = {4: 6, 5: 4, 6: 3}  # index of last selectable round
LIMIT = {4: 7, 5: 6, 6: 5}
BLOCKS = {n: (20409600000 + n * 10000, 20409601000 + n * 10000)
          for n in (4, 5, 6)}
MODES = ("champion", "terminal_obsolete", "terminal_any",
         "all_obsolete", "all_any")


def target_monopoly(mode, hand, target, history, proposal, players):
    """Pure legal decision function: own hand and public attributed history."""
    if mode not in MODES or players not in PHASE:
        raise ValueError("H506 only supports original 4/5/6 modes")
    if mode == "champion" or proposal == target:
        return proposal, None
    if mode.startswith("terminal") and len(history) != PHASE[players]:
        return proposal, None
    if mode.endswith("obsolete") and proposal >= target:
        return proposal, None
    own = Counter(hand)
    if not own[target]:
        return proposal, None
    spent = sum(1 for _, moves, _ in history
                for _, value in moves if value == target)
    if spent + own[target] != 3:
        return proposal, None
    # The player's selection is collision-free at the current target,
    # even if their remaining hand contains two or three copies of it.
    return target, {"owned": own[target], "public": spent,
                    "target": target, "proposal": proposal}


class MonopolyTarget:
    def __init__(self, players, mode):
        if players not in PHASE or mode not in MODES[1:]:
            raise ValueError("unknown original standard player count/mode")
        self.players, self.mode = players, mode
        self.champion = champion_standard(players)
        self.own_changed = set()
        self.changes = Counter()
        self.fallback = Counter()
        self.first_change = None

    def __call__(self, hand, target, history, seat, rng):
        if len(hand) == 1:
            return hand[0]  # compulsory final FIVE/SIX row, or forced FOUR seat
        if seat in self.own_changed:
            self.fallback["own_seat_after_change"] += 1
            return lowest_useful(hand, target, history, seat, rng)
        try:
            proposal = self.champion(hand, target, history, seat, rng)
        except (AssertionError, ValueError, IndexError, KeyError):
            # Changed public histories may have zero probability under the
            # champion's opening-conditioned posterior; no secret repair.
            self.fallback["local_undefined_posterior"] += 1
            return lowest_useful(hand, target, history, seat, rng)
        if proposal not in hand:
            raise AssertionError("champion proposed a card not in the own hand")
        chosen, proof = target_monopoly(
            self.mode, hand, target, history, proposal, self.players)
        if proof is not None:
            self.own_changed.add(seat)
            self.changes["total"] += 1
            for name, value in (("target", target), ("seat", seat),
                                ("round", len(history)+1),
                                ("owned", proof["owned"]),
                                ("proposed", proposal)):
                self.changes[name+"_"+str(value)] += 1
            if self.first_change is None:
                self.first_change = (len(history), seat, target,
                                     proposal, proof["owned"], proof["public"])
        return chosen


def paired_p(rescues, regressions):
    n = rescues + regressions
    if not n:
        return 1.0
    k = min(rescues, regressions)
    return min(1.0, 2 * sum(comb(n,j) for j in range(k+1)) / 2**n)


def trial(players, start, games=300):
    if players not in PHASE or start not in BLOCKS[players] or not 2 <= games <= 300:
        raise ValueError("H506 is restricted to frozen fresh original development blocks")
    flags = {mode: bytearray(games) for mode in MODES}
    changes = {mode: Counter() for mode in MODES[1:]}
    fallbacks = {mode: Counter() for mode in MODES[1:]}
    observations = Counter()
    witnesses = {}
    for i in range(games):
        seed = start + i
        hands = deal(players, Random(seed))
        expected = [8,8,7,7] if players == 4 else [30//players]*players
        assert list(map(len, hands)) == expected
        assert Counter(x for hand in hands for x in hand) == Counter(
            {rank:3 for rank in range(1,11)})
        histories = {}
        for mode in MODES:
            policy = (champion_standard(players) if mode == "champion"
                      else MonopolyTarget(players, mode))
            won, hist = play(hands, policy, Random(seed+10000000),
                             cards_per_turn=1, trace=True)
            assert replay(hands, hist, players) == won, (seed, mode, "physical replay")
            assert won or len(hist) == LIMIT[players]
            assert len(hist) <= LIMIT[players]
            assert all(tuple(seat for seat,_ in moves) == tuple(range(players))
                       for _,moves,_ in hist)
            histories[mode] = hist
            flags[mode][i] = int(won)
            if mode != "champion":
                changes[mode].update(policy.changes)
                fallbacks[mode].update(policy.fallback)
                if policy.first_change is not None:
                    observations[mode+"_change_games"] += 1
                    round_idx, seat, t, proposed, own, public = policy.first_change
                    assert own + public == 3 and t != proposed
                    assert round_idx < LIMIT[players]
                    if mode.startswith("terminal"):
                        assert round_idx == PHASE[players]
                    # All publicly visible prior rounds remain control-identical
                    # until the first intervention, regardless of private hands.
                    assert hist[:round_idx] == histories["champion"][:round_idx], (
                        seed, mode, "first divergence had inconsistent public prefix")
                else:
                    assert hist == histories["champion"], (
                        seed, mode, "policy changed without certificate")
        for mode in MODES[1:]:
            if histories[mode] != histories["champion"]:
                observations[mode+"_different_histories"] += 1
                witnesses.setdefault(mode+"_different", seed)
                if flags[mode][i] > flags["champion"][i]:
                    witnesses.setdefault(mode+"_rescue", seed)
                if flags[mode][i] < flags["champion"][i]:
                    witnesses.setdefault(mode+"_regression", seed)
        if (i+1)%50 == 0:
            print("H506_PROGRESS", players, start, i+1, flush=True)
    wins = {mode: sum(f) for mode,f in flags.items()}
    versus = {}
    for mode in MODES[1:]:
        r = sum(a==1 and b==0 for a,b in zip(flags[mode],flags["champion"]))
        d = sum(a==0 and b==1 for a,b in zip(flags[mode],flags["champion"]))
        versus[mode] = {"rescues": r, "regressions": d, "net": r-d,
                        "paired_two_sided_p": paired_p(r,d)}
        assert wins[mode]-wins["champion"] == r-d
    result = {"experiment": "H506", "players": players, "start": start,
              "games": games, "wins": wins, "against_champion": versus,
              "changes": {k:dict(v) for k,v in changes.items()},
              "fallback": {k:dict(v) for k,v in fallbacks.items()},
              "observed": dict(observations), "witnesses": witnesses,
              "flags_hex": {k:bytes(v).hex() for k,v in flags.items()},
              "original_deal_replayed": True,
              "status": "frozen independent development; no championship holdouts"}
    print("H506_COMPLETE "+json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--players", type=int, choices=(4,5,6), required=True)
    p.add_argument("--start", type=int, required=True)
    p.add_argument("--games", type=int, default=300)
    a = p.parse_args()
    trial(a.players, a.start, a.games)
