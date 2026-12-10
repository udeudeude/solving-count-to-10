"""H450: public-obsolete-budget scarcity protocol, ORIGINAL 4/5/6 standard.

A frozen prospective test of the H446 surplus/filler conservation conjecture.
The only inputs to a LIVE action are one's own hand, full attributable public
history, seat, target and permitted policy-local memory. No real opponent hand,
oracle feasibility or future row enters action selection. Opening is unchanged;
FOUR differs only in its seventh/final row, FIVE/SIX only in their penultimate
row, so no changed opening is fed to an incorrectly conditioned optimizer.
"""
import argparse
from collections import Counter
import json
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

ROUNDS = {4: 7, 5: 6, 6: 5}
STAGE = {4: 6, 5: 4, 6: 3}
STARTS = {4: (20407140000, 20407141000),
          5: (20407150000, 20407151000),
          6: (20407160000, 20407161000)}
GAMES = 300


def public_budget(history, target, players):
    """Entirely reconstructible from public attributed plays; no private hands."""
    if players not in STAGE or len(history) != STAGE[players] or not 1 <= target <= 10:
        raise ValueError("wrong public decision stage")
    shown = Counter()
    for before, moves, after in history:
        if not 1 <= before <= 10 or after < before or after > 11:
            raise ValueError("invalid public row target")
        if tuple(seat for seat, _ in moves) != tuple(range(players)):
            raise ValueError("public row missing an active player or attribution")
        for seat, value in moves:
            if not 1 <= value <= 10:
                raise ValueError("invalid physical rank")
            shown[value] += 1
    if any(shown[v] > 3 for v in range(1, 11)):
        raise ValueError("public count exceeds original three copies")
    live = sum(shown[v] < 3 for v in range(target, 11))
    surplus = sum(max(0, 2 - shown[v]) for v in range(target, 11))
    unplayed = 30 - players * len(history)
    obsolete = unplayed - live - surplus
    if obsolete < 0:
        raise AssertionError("original deck budget violated")
    if obsolete != sum(3-shown[v] for v in range(1, target)):
        raise AssertionError("public filler arithmetic error")
    return dict(obsolete=obsolete, surplus=surplus, live=live,
                unplayed=unplayed, extinct=sum(shown[v] == 3
                for v in range(target, 11)))


def public_nominee(history, target, players):
    """A public deterministic single-seat election, no private bids or talk."""
    if len(history) != STAGE[players]:
        raise ValueError("wrong public stage")
    digest = target + sum((i + 1) * (seat + 1) * rank
                          for i, (_before, moves, _after) in enumerate(history)
                          for seat, rank in moves)
    # In FOUR, only the two 8-card seats retain a seventh-row choice.
    return digest % (2 if players == 4 else players)


class H450Scarcity:
    """Target-now substitution only for an eligible own target/obsolete pair.

    'nominee' allows a single publicly nominated seat to change, while
    'broadcast' lets every individually eligible seat switch concurrently.
    Both use the same public scarcity threshold and original champions.
    """
    def __init__(self, players, mode, reference=None):
        if players not in STAGE or mode not in ("nominee", "broadcast"):
            raise ValueError("frozen FOUR/FIVE/SIX modes")
        self.players = players
        self.mode = mode
        self.reference = champion_standard(players) if reference is None else reference

    def __call__(self, hand, target, history, seat, rng):
        incumbent = self.reference(hand, target, history, seat, rng)
        if (len(history) != STAGE[self.players] or target > 10
                or len(hand) < 2):
            return incumbent
        budget = public_budget(history, target, self.players)
        if (budget["extinct"] or budget["surplus"] < 1
                or budget["obsolete"] > self.players // 2 + 1):
            return incumbent
        if (target not in hand or incumbent == target
                or not any(v < target for v in hand)):
            return incumbent
        if self.mode == "nominee" and seat != public_nominee(
                history, target, self.players):
            return incumbent
        return target


def paired(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("matched nonempty source vectors required")
    rescued = sum(bool(x) and not bool(y) for x, y in zip(a, b))
    regressed = sum(bool(y) and not bool(x) for x, y in zip(a, b))
    discordant = rescued + regressed
    exact = (min(1.0, 2 * sum(comb(discordant, k)
                    for k in range(min(rescued, regressed) + 1))
                    / (2 ** discordant)) if discordant else 1.0)
    return dict(rescues=rescued, regressions=regressed,
                net=rescued-regressed,
                delta_percentage_points=100*(rescued-regressed)/len(a),
                discordant=discordant, exact_two_sided_p=exact)


def cohort(players, start, games=GAMES):
    if (players not in STARTS or start not in STARTS[players]
            or not 2 <= games <= GAMES):
        raise ValueError("unregistered H450 original development block")
    flags = {k: bytearray(games) for k in
             ("champion", "nominee", "broadcast",
              "nominee_changed", "broadcast_changed")}
    witnesses = {}
    counters = Counter()
    for i in range(games):
        seed = start+i
        original = deal(players, Random(seed))
        expected = (8,8,7,7) if players == 4 else (30//players,)*players
        assert tuple(map(len, original)) == expected
        assert Counter(v for hand in original for v in hand) == Counter(
            {v:3 for v in range(1,11)})
        traces = {}
        arms = {"champion": champion_standard(players),
                "nominee": H450Scarcity(players, "nominee"),
                "broadcast": H450Scarcity(players, "broadcast")}
        for name, agent in arms.items():
            won, hist = play(original, agent, Random(seed+10000000),
                             trace=True, cards_per_turn=1)
            assert (independent_replay(original, hist) > 10) == won
            assert len(hist) <= ROUNDS[players]
            assert won or len(hist) == ROUNDS[players]
            assert all(tuple(s for s, _ in moves) == tuple(range(players))
                       for _t, moves, _u in hist)
            flags[name][i] = int(won)
            traces[name] = hist
        reference = traces["champion"]
        if len(reference) > STAGE[players]:
            prefix = reference[:STAGE[players]]
            before = reference[STAGE[players]][0]
            b = public_budget(prefix, before, players)
            remain = [list(h) for h in original]
            for _t,moves,_u in prefix:
                for seat,v in moves:
                    remain[seat].remove(v)
            assert sum(v < before for hand in remain for v in hand) == b["obsolete"]
            assert sum(v >= before for hand in remain for v in hand) == b["live"]+b["surplus"]
            counters["eligible_decision_rows"] += 1
            counters["scarce_public_rows"] += int(
                b["extinct"] == 0 and b["surplus"] >= 1
                and b["obsolete"] <= players//2+1)
            counters["public_obsolete_total"] += b["obsolete"]
        for mode in ("nominee","broadcast"):
            changed = traces[mode] != reference
            flags[mode+"_changed"][i] = int(changed)
            counters[mode+"_changed"] += int(changed)
            assert traces[mode][:STAGE[players]] == reference[:STAGE[players]]
            if changed:
                witnesses.setdefault(mode+"_change",seed)
            if flags[mode][i] and not flags["champion"][i]:
                witnesses.setdefault(mode+"_rescue",seed)
            if flags["champion"][i] and not flags[mode][i]:
                witnesses.setdefault(mode+"_regression",seed)
        if (i+1)%50 == 0:
            print("H450_PROGRESS",players,start,i+1,flush=True)
    out = dict(experiment="H450", players=players, start=start, games=games,
               original_physical_deck=True,
               all_complete_games_independently_replayed=True,
               wins={k:sum(flags[k]) for k in ("champion","nominee","broadcast")},
               paired={m:paired(flags[m],flags["champion"])
                       for m in ("nominee","broadcast")},
               diagnostic=dict(counters), first_witnesses=witnesses,
               flags_hex={k:bytes(v).hex() for k,v in flags.items()},
               caveat="Original-deck paired DEVELOPMENT ONLY. Public S/O and own cards in live policy. Promotion gate BOTH independent blocks positive and exact two-sided p<.0025. No championship holdouts used.")
    print("H450_COMPLETE " + json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=GAMES)
    a=parser.parse_args()
    cohort(a.players,a.start,a.games)
