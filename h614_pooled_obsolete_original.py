"""H614: prospective pooling of split-owner evidence and obsolete-only guard.
Uses only own hand and attributed public actions at live play. FOUR is
observational until altered-codebook final posterior can be recomputed.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass, field
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h609_public_parity_turnstile import H609ParityTempo
from h611_weighted_holder_atlas import (
    CAP, STARTS, LearnedTurnstile, evaluate_masks, masks_from_train,
    observe, paired, public_source,
)

BLOCKS = {4: (20614040000, 20614140000),
          5: (20614050000, 20614150000),
          6: (20614060000, 20614160000)}
GAMES = 200


@dataclass
class ObsoleteOnlyGlobal:
    players: int
    global_mask: int
    base: object = field(init=False, repr=False)

    def __post_init__(self):
        if self.players not in (5, 6) or not 0 <= self.global_mask < (1 << self.players):
            raise ValueError("FIVE/SIX live strategy with valid public mask required")
        self.base = champion_standard(self.players)

    def __call__(self, hand, target, history, seat, rng):
        proposed = self.base(hand, target, history, seat, rng)
        if len(history) != CAP[self.players] - 2:
            return proposed
        if public_source(history, target) is None:
            return proposed
        copies = hand.count(target)
        if copies == 2:
            return target  # private exact monopoly certificate
        if copies != 1 or len(set(hand)) < 2:
            return proposed
        if (self.global_mask >> seat) & 1:
            return target
        if proposed != target:
            return proposed
        obsolete = [v for v in set(hand) if v < target]
        return max(obsolete) if obsolete else proposed


def one_block(n, start, games, global_mask, by_source):
    events, statuses, observed_wins = observe(n, start, games)
    result = dict(seed_start=start, n_deals=games,
                  champion_observation_wins=observed_wins,
                  physical_status=statuses,
                  one_shot_split=evaluate_masks(n, events, global_mask, by_source))
    if n == 4:
        result["full_game"] = None
        return result

    flags = {k: [] for k in ("champion", "parity", "source", "global", "obsolete_only")}
    changes = Counter()
    for i in range(games):
        seed = start + i
        hands = deal(n, Random(seed))
        policies = {
            "champion": champion_standard(n),
            "parity": H609ParityTempo(n, "turnstile"),
            "source": LearnedTurnstile(n, by_source),
            "global": LearnedTurnstile(n, (global_mask,) * n),
            "obsolete_only": ObsoleteOnlyGlobal(n, global_mask),
        }
        traces = {}
        for mode, policy in policies.items():
            won, history = play(hands, policy, Random(seed + 10000000),
                                trace=True, cards_per_turn=1)
            assert (independent_replay(hands, history) > 10) == won
            assert len(history) <= CAP[n] and (won or len(history) == CAP[n])
            flags[mode].append(int(won))
            traces[mode] = history
        for mode in flags:
            assert traces[mode][:CAP[n]-2] == traces["champion"][:CAP[n]-2]
            if mode != "champion":
                changes[mode] += int(traces[mode] != traces["champion"])
        if (i+1) % 50 == 0:
            print("H614_PROGRESS", n, start, i+1, flush=True)

    assert observed_wins == sum(flags["champion"])
    result["full_game"] = dict(
        wins={k: sum(v) for k, v in flags.items()},
        flags_hex={k: bytes(v).hex() for k, v in flags.items()},
        paired_vs_champion={k: paired(v, flags["champion"])
                            for k, v in flags.items() if k != "champion"},
        paired_global_vs_source=paired(flags["global"], flags["source"]),
        paired_obsolete_vs_global=paired(flags["obsolete_only"], flags["global"]),
        changed_transcripts=dict(changes), independent_physical_replay=True)
    return result


def study(n, games=GAMES, block=None):
    if n not in BLOCKS or not 2 <= games <= GAMES or block not in (0, 1):
        raise ValueError("frozen original STANDARD count, block, sample limits")
    train, train_status, train_wins = observe(n, STARTS[n][0], GAMES)
    global_mask, sources = masks_from_train(n, train)
    source_count = [sum(e[0] == s for e in train) for s in range(n)]
    assert sum(source_count) == len(train)
    result = dict(
        experiment="H614", variant=n, train_seed_start=STARTS[n][0],
        train_status=train_status, train_champion_wins=train_wins,
        train_split_by_source=source_count, global_mask=global_mask,
        source_masks=list(sources), tested_blocks=[
            one_block(n, BLOCKS[n][block], games, global_mask, sources)],
        limits="Development only; FOUR observational; split predictions are not full-game wins")
    print("H614_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    a.add_argument("--block", type=int, choices=(0, 1), required=True)
    a.add_argument("--games", type=int, default=GAMES)
    v = a.parse_args()
    study(v.players, v.games, v.block)
