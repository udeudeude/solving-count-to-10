"""H229: prospective ORIGINAL FOUR/FIVE/SIX private monopoly opening-ceiling study.

This is an OPENING-only physical upper-bound screen, NOT a real-game champion
and NOT a viable changed-opening Bayesian terminal. At each live decision only
the seat's own cards, target, public attributable history and fixed convention
are available. The offline omniscient final-two-turn oracle runs *after* play.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h196_bidirectional_six import exact_paired_p
from h219_last_copy_guard import SIZES
from standard_champions import champion_standard

MODES = ("monopoly_obsolete", "monopoly_surplus", "two_copy_obsolete",
         "far_future_obsolete")
STARTS = {
    4: (1601400000, 1602400000),
    5: (1601500000, 1602500000),
    6: (1601600000, 1602600000),
}
COUNT = 1500


def h229_selection(hand, target, history, intended, players, mode):
    """Apply a prospectively frozen own-hand/public-only opening intervention.

    A private numerical monopoly is *certain*: own multiplicity exactly equals
    all physically surviving copies inferred from the public spent tally.
    An actor never needs to learn any other seat's actual hidden cards.
    """
    if (players not in SIZES or mode not in MODES or not hand or
            intended not in hand or not 1 <= target <= 10):
        raise ValueError("invalid H229 one-card selection")
    if intended <= target:
        return intended
    spent = Counter(v for _before, moves, _after in history
                    for _seat, v in moves)
    own = Counter(hand)
    if spent[intended] + own[intended] > 3:
        raise ValueError("hand/public history violate original three-copy deck")
    monopoly = own[intended] == 3-spent[intended]
    if mode.startswith("monopoly"):
        intervene = monopoly
    elif mode == "two_copy_obsolete":
        intervene = monopoly or spent[intended] >= 1
    else:
        # At most one new target rank per active played card this round:
        # rank >= target + active seats cannot advance this round.
        intervene = intended >= target+players
    if not intervene:
        return intended
    obsolete = sorted({v for v in hand if v < target and v != intended})
    if obsolete:
        return max(obsolete, key=lambda v: (own[v], spent[v], v))
    if mode != "monopoly_surplus":
        return intended
    alternatives = [v for v in sorted(set(hand))
                    if v > target and v != intended
                    and 3-spent[v] >= 2
                    and own[v] < 3-spent[v]]
    if not alternatives:
        return intended
    # Discard a more fungible future rank rather than the one privately
    # monopolized. Prefer a duplicated card and ample public supply.
    return max(alternatives,
               key=lambda v: (own[v] >= 2, 3-spent[v], v))


@dataclass(frozen=True)
class H229Opening:
    players: int
    mode: str

    def __post_init__(self):
        if self.players not in SIZES or self.mode not in MODES:
            raise ValueError("H229 supports only preregistered 4/5/6 modes")

    def __call__(self, hand, target, history, seat, rng):
        if len(history) >= CUT[self.players]:
            # A changed opening INVALIDATES the old Bayesian posterior.
            # This legal generic continuation is for source replay ONLY.
            return min(hand)
        intended = champion_standard(self.players)(
            hand, target, history, seat, rng)
        return h229_selection(hand, target, history, intended,
                              self.players, self.mode)


def opening_certificate(players, hands, policy):
    target, public, residual = opening_only(hands, players, policy)
    possible = bool(omniscient_two_rounds(target, residual))
    public_dead = bool(fatal_public_rank(target, public))
    if public_dead and possible:
        raise AssertionError("publicly extinct necessary rank was winnable")
    for round_number, (_before, moves, _after) in enumerate(public):
        assert tuple(seat for seat, _v in moves) == tuple(
            seat for seat, initial in enumerate(hands)
            if round_number < len(initial)), (players, round_number)
    return int(possible), int(public_dead), int(target > 10), public


def cohort(players, start, count=COUNT, audit=4):
    if (players not in STARTS or start not in STARTS[players] or
            not 2 <= count <= COUNT or not 0 <= audit <= count):
        raise ValueError("H229 only frozen original physical blocks")
    arms = {"champion": champion_standard(players)}
    arms.update({m: H229Opening(players, m) for m in MODES})
    results = {name: bytearray(count) for name in arms}
    counts = Counter()
    witnesses = {}
    for i in range(count):
        seed = start+i
        actual_hands = deal(players, Random(seed))
        assert tuple(map(len, actual_hands)) == SIZES[players]
        assert Counter(x for h in actual_hands for x in h) == Counter(
            {v: 3 for v in range(1, 11)})
        transcripts = {}
        for name, policy in arms.items():
            viable, dead, early, public = opening_certificate(
                players, actual_hands, policy)
            results[name][i] = viable
            transcripts[name] = public
            counts[(name, "public_dead")] += dead
            counts[(name, "early_win")] += early
            counts[(name, "other_impossible")] += int(
                not viable and not dead)
            if i < audit:
                won, full = play(actual_hands, policy,
                                 Random(seed+10000000),
                                 trace=True, cards_per_turn=1)
                assert full[:len(public)] == public
                assert (independent_replay(actual_hands, full)>10) == won
                assert not won or viable
                for round_no, (_before, moves, _after) in enumerate(full):
                    expected = tuple(s for s, h in enumerate(actual_hands)
                                     if len(h)>round_no)
                    assert tuple(s for s, _v in moves)==expected
        for mode in MODES:
            if transcripts[mode] != transcripts["champion"]:
                counts[(mode, "changed_prefix")] += 1
                witnesses.setdefault((mode, "changed"), seed)
            if results[mode][i] and not results["champion"][i]:
                witnesses.setdefault((mode, "rescue"), seed)
            if results["champion"][i] and not results[mode][i]:
                witnesses.setdefault((mode, "regression"), seed)
        if (i+1) % 300 == 0:
            print("H229_PROGRESS", players, start, i+1,
                  "feasible", {name: sum(a) for name, a in results.items()},
                  flush=True)
    print("H229_COMPLETE", players, start, count,
          "physically_feasible", {name: sum(x) for name,x in results.items()},
          "counters", {str(k): v for k,v in counts.items()},
          "witnesses", {str(k): v for k,v in witnesses.items()},
          flush=True)
    for mode in MODES:
        r = sum(int(new and not old) for old,new in zip(
            results["champion"], results[mode]))
        l = sum(int(old and not new) for old,new in zip(
            results["champion"], results[mode]))
        print("H229_PAIRED", players, start, mode,
              "rescues",r,"regressions",l,
              "delta_pp",100*(r-l)/count,
              "paired_exact_p",exact_paired_p(r,l),flush=True)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",nargs="?",type=int,default=COUNT)
    args = parser.parse_args()
    cohort(args.players,args.start,args.count)
