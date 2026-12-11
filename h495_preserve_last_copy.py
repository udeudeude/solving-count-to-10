"""H495 prospective original-deck last-copy conservation, 4/5/6 STANDARD.

No hidden teammate hands or simultaneous choices are passed to a decision.
Opening follows qualified independent champions; one last selectable row may
replace a future card with a privately held obsolete one.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import replay
from h492_certified_rank_cascade import paired_p

PHASE = {4: 6, 5: 4, 6: 3}
LIMIT = {4: 7, 5: 6, 6: 5}
BLOCKS = {n: (20409200000 + n * 10000, 20409201000 + n * 10000)
          for n in PHASE}
MODES = ("champion", "last_copy", "last_copy_far", "scarce_copy")


def conserve_choice(mode, hand, target, history, proposed):
    """Only own hand and attributable *past* rows; no other hidden hand input.

    Under a final-copy certificate, preserve a future v rather than spending
    it before counting through the intervening numbers. This is an empirical
    intervention and is not asserted to improve every possible complete deal.
    """
    if mode not in MODES:
        raise ValueError("unknown preservation mode")
    if (mode == "champion" or not 4 <= target <= 9 or
            len(hand) < 2 or proposed <= target):
        return proposed
    obsolete = [v for v in hand if v < target]
    if not obsolete:
        return proposed
    played = Counter(card for _, row, _ in history for _, card in row)
    if mode == "last_copy" and played[proposed] != 2:
        return proposed
    if mode == "last_copy_far" and not (
            played[proposed] == 2 and proposed >= target + 2):
        return proposed
    if mode == "scarce_copy" and played[proposed] < 1:
        return proposed
    return min(obsolete)


class PreserveLastCopy:
    def __init__(self, players, mode):
        if players not in PHASE or mode not in MODES[1:]:
            raise ValueError("unsupported STANDARD player count/mode")
        self.players, self.mode = players, mode
        self.champion = champion_standard(players)
        self.changes = Counter()

    def __call__(self, hand, target, history, seat, rng):
        if len(history) > PHASE[self.players] and len(hand) == 1:
            return hand[0]  # compulsory, and avoid changed-policy stale posterior
        proposal = self.champion(hand, target, history, seat, rng)
        if len(history) != PHASE[self.players]:
            return proposal
        chosen = conserve_choice(self.mode, hand, target, history, proposal)
        if chosen != proposal:
            assert chosen in hand and chosen < target < proposal
            self.changes["total"] += 1
            self.changes["seat_" + str(seat)] += 1
            self.changes["target_" + str(target)] += 1
            self.changes["held_" + str(proposal)] += 1
            self.changes["spent_obsolete_" + str(chosen)] += 1
        return chosen


def trial(players, start, games=300):
    if players not in PHASE or start not in BLOCKS[players] or not 1 <= games <= 300:
        raise ValueError("only pre-registered H495 original development cohorts")
    flags = {mode: bytearray(games) for mode in MODES}
    changes = {mode: Counter() for mode in MODES[1:]}
    observed = Counter()
    witnesses = {}
    for i in range(games):
        seed = start + i
        hands = deal(players, Random(seed))
        lengths = [8,8,7,7] if players == 4 else [30 // players] * players
        assert list(map(len, hands)) == lengths
        assert Counter(c for hand in hands for c in hand) == Counter(
            {rank: 3 for rank in range(1, 11)})
        histories = {}
        for mode in MODES:
            policy = (champion_standard(players) if mode == "champion"
                      else PreserveLastCopy(players, mode))
            won, hist = play(hands, policy, Random(seed + 10000000),
                             trace=True, cards_per_turn=1)
            assert replay(hands, hist, players) == won, (seed, mode, "physical")
            assert len(hist) <= LIMIT[players]
            assert won or len(hist) == LIMIT[players]
            assert all(tuple(seat for seat, _ in row) == tuple(range(players))
                       for _, row, _ in hist)
            flags[mode][i] = int(won)
            histories[mode] = hist
            if mode != "champion":
                changes[mode].update(policy.changes)
        baseline = histories["champion"]
        phase = PHASE[players]
        if len(baseline) > phase:
            observed["target_" + str(baseline[phase][0])] += 1
        for mode in MODES[1:]:
            hist = histories[mode]
            assert hist[:min(phase,len(hist),len(baseline))] == (
                baseline[:min(phase,len(hist),len(baseline))]), (
                seed, mode, "different pre-intervention history")
            if hist != baseline:
                observed[mode + "_history_changed"] += 1
                assert len(baseline) > phase and len(hist) > phase
                witnesses.setdefault(mode + "_changed", seed)
                if flags[mode][i] > flags["champion"][i]:
                    witnesses.setdefault(mode + "_rescue", seed)
                if flags[mode][i] < flags["champion"][i]:
                    witnesses.setdefault(mode + "_regression", seed)
        if (i + 1) % 50 == 0:
            print("H495_PROGRESS", players, start, i + 1, flush=True)
    wins = {mode: sum(flags[mode]) for mode in MODES}
    versus = {}
    for mode in MODES[1:]:
        rescues = sum(a == 1 and b == 0 for a, b in
                      zip(flags[mode], flags["champion"]))
        regressions = sum(a == 0 and b == 1 for a, b in
                          zip(flags[mode], flags["champion"]))
        versus[mode] = {
            "rescues": rescues, "regressions": regressions,
            "net": rescues - regressions,
            "paired_two_sided_p": paired_p(rescues, regressions)}
        assert wins[mode] - wins["champion"] == rescues - regressions
    result = {
        "experiment": "H495", "players": players, "start": start,
        "games": games, "wins": wins, "against_champion": versus,
        "changes": {k: dict(v) for k, v in changes.items()},
        "observed": dict(observed), "witnesses": witnesses,
        "flags_hex": {k: bytes(v).hex() for k, v in flags.items()},
        "original_deal_replayed": True,
        "status": "frozen NEW original development, untouched championship holdouts"}
    print("H495_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, choices=(4,5,6), required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--games", type=int, default=300)
    args = parser.parse_args()
    trial(args.players, args.start, args.games)
