"""H455 original-deck STRICT obsolete-incumbent-only correction and paired trial.

H450 as implemented inadvertently permitted replacements of needed future cards.
Keep H450 untouched. This independent policy adds the missing incumbent<target
guard, preregistered on new physical original 4/5/6 development seeds.
"""
import argparse
from collections import Counter
import json
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h450_public_filler_bank import H450Scarcity, public_budget, public_nominee, paired
from standard_champions import champion_standard

STARTS = {4:(20407340000,20407341000),
          5:(20407350000,20407351000),
          6:(20407360000,20407361000)}
ROUNDS = {4:7,5:6,6:5}
STAGE = {4:6,5:4,6:3}
GAMES = 300


class H455Strict:
    def __init__(self, players, mode, reference=None):
        if players not in STAGE or mode not in ("nominee", "broadcast"):
            raise ValueError("only frozen strict 4/5/6 nominee or broadcast")
        self.players = players
        self.mode = mode
        self.reference = champion_standard(players) if reference is None else reference

    def __call__(self, hand, target, history, seat, rng):
        incumbent = self.reference(hand, target, history, seat, rng)
        if (len(history) != STAGE[self.players] or not 1 <= target <= 10
                or len(hand) < 2 or target not in hand
                or incumbent >= target):  # H455's single substantive change.
            return incumbent
        b = public_budget(history, target, self.players)
        if (b["extinct"] or b["surplus"] < 1
                or b["obsolete"] > self.players//2 + 1):
            return incumbent
        if (self.mode == "nominee" and seat !=
                public_nominee(history, target, self.players)):
            return incumbent
        return target


def cohort(players, start, games=GAMES):
    if (players not in STARTS or start not in STARTS[players]
            or not 2 <= games <= GAMES):
        raise ValueError("unregistered fresh H455 source block")
    modes = ("champion","strict_nominee","strict_broadcast",
             "old_nominee","old_broadcast")
    flags = {key:bytearray(games) for key in modes}
    for name in modes[1:]:
        flags[name+"_changed"] = bytearray(games)
    first = {}
    events = Counter()
    for i in range(games):
        seed = start+i
        original = deal(players, Random(seed))
        expected = (8,8,7,7) if players==4 else (30//players,)*players
        assert tuple(map(len, original)) == expected
        assert Counter(x for h in original for x in h) == Counter(
            {x:3 for x in range(1,11)})
        arms = {
            "champion":champion_standard(players),
            "strict_nominee":H455Strict(players,"nominee"),
            "strict_broadcast":H455Strict(players,"broadcast"),
            "old_nominee":H450Scarcity(players,"nominee"),
            "old_broadcast":H450Scarcity(players,"broadcast")}
        traces = {}
        for name, agent in arms.items():
            won, hist = play(original,agent,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            assert int(independent_replay(original,hist)>10) == int(won)
            assert won or len(hist)==ROUNDS[players]
            assert len(hist) <= ROUNDS[players]
            assert all(tuple(s for s,_ in moves)==tuple(range(players))
                       for _before,moves,_after in hist)
            traces[name] = hist
            flags[name][i] = int(won)
        ref = traces["champion"]
        for name in modes[1:]:
            h = traces[name]
            assert h[:STAGE[players]]==ref[:STAGE[players]]
            changed = h != ref
            flags[name+"_changed"][i] = int(changed)
            events[name+"_changed"] += int(changed)
            if not changed:
                continue
            first.setdefault(name+"_change",seed)
            if flags[name][i] and not flags["champion"][i]:
                first.setdefault(name+"_rescue",seed)
            elif not flags[name][i] and flags["champion"][i]:
                first.setdefault(name+"_regression",seed)
            oldtarget = ref[STAGE[players]][0]
            assert h[STAGE[players]][0] == oldtarget
            oldrow = dict(ref[STAGE[players]][1])
            newrow = dict(h[STAGE[players]][1])
            assert tuple(oldrow)==tuple(range(players))
            for seat in range(players):
                before = oldrow[seat]
                after = newrow[seat]
                if before == after:
                    continue
                assert after == oldtarget
                if before < oldtarget:
                    events[name+"_obsolete_moves"] += 1
                else:
                    assert before > oldtarget
                    events[name+"_future_moves"] += 1
                    first.setdefault(name+"_future_change", seed)
                    assert name.startswith("old_"), (
                        "STRICT treatment illegally replaced future rank",seed,name)
        if (i+1)%50 == 0:
            print("H455_PROGRESS",players,start,i+1,flush=True)
    out = {
        "experiment":"H455","players":players,"start":start,"games":games,
        "original_deck_verified":True,"full_games_replayed":True,
        "wins":{name:sum(flags[name]) for name in modes},
        "paired":{name:paired(flags[name],flags["champion"]) for name in modes[1:]},
        "mechanisms":dict(events),"witnesses":first,
        "flags_hex":{name:bytes(data).hex() for name,data in flags.items()},
        "scope":"FRESH DEVELOPMENT ONLY; strictly corrected H450 charter; no holdouts"
    }
    print("H455_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--players",type=int,choices=(4,5,6),required=True)
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=GAMES)
    args=ap.parse_args()
    cohort(args.players,args.start,args.games)
