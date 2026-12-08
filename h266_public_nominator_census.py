"""H266: prospective public-nominee census, not a winning-policy trial.

Use original H262/H216/H196 one-card games. At a publicly defined
third-last target/two-surviving-copies opportunity, compare nominations
using only attributed public history. AFTER the game, test whether the
nominee really had a target, and independently compute a single-round
card substitution with the source champion's other plays fixed.
Never expose true other hands to a live strategy or count shadow wins.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h265_rank_mutex_standard import mutex_action

CUT = {4: 5, 5: 3, 6: 2}
SEEDS = {4: (1851400000, 1852400000),
         5: (1851500000, 1852500000),
         6: (1851600000, 1852600000)}
SAMPLE = {4: 250, 5: 350, 6: 350}
SIZES = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}
MODES = ("rotate", "same_spender", "after_spender", "before_spender",
         "rotate_previous", "rotate_next", "opposite_spender", "rank_owner",
         "last_predecessor", "least_future_exposed")


def eligible(players, trace):
    cut = CUT[players]
    if len(trace) <= cut:
        return False
    t = trace[cut][0]
    return 2 <= t <= 10 and sum(v == t for _, moves, _ in trace[:cut]
                                 for _, v in moves) == 1


def public_nominees(players, target, prefix):
    """An unambiguous policy-blind appointment using NO private hands."""
    cut = CUT[players]
    if len(prefix) != cut:
        raise ValueError("wrong public third-last cut")
    prior = [s for _, moves, _ in prefix for s, v in moves if v == target]
    if len(prior) != 1:
        raise ValueError("must have exactly one publicly spent target")
    earlier_spender = prior[0]
    rotation = (target - 1 + cut) % players
    # Last publicly attributable predecessor; no such play -> rotation.
    predecessor = [(i, s) for i, (_, moves, _) in enumerate(prefix)
                   for s, v in moves if v == target - 1]
    last_predecessor = max(predecessor)[1] if predecessor else rotation
    # Prefer a player with fewer already-exposed future ranks. Rotating
    # tie-break is determined solely by public history.
    exposure = Counter(s for _, moves, _ in prefix
                       for s, v in moves if v > target)
    least_exposed = min(range(players),
                        key=lambda s: (exposure[s], (s-rotation) % players))
    nominees = {
        "rotate": rotation,
        "same_spender": earlier_spender,
        "after_spender": (earlier_spender + 1) % players,
        "before_spender": (earlier_spender - 1) % players,
        "rotate_previous": (rotation - 1) % players,
        "rotate_next": (rotation + 1) % players,
        "opposite_spender": (earlier_spender + players//2) % players,
        "rank_owner": (target - 1) % players,
        "last_predecessor": last_predecessor,
        "least_future_exposed": least_exposed,
    }
    if tuple(nominees) != MODES or any(not 0 <= s < players for s in nominees.values()):
        raise AssertionError("nonpublic invalid nominee")
    return nominees


def counted_after(before, moves):
    counts = Counter(v for _, v in moves)
    t = before
    while t <= 10 and counts[t] == 1:
        t += 1
    return t


def observe(players, physical, trace, won, seed):
    """AFTER-GAME only: full hands used solely for an evaluation label."""
    if not eligible(players, trace):
        return None
    cut = CUT[players]
    prefix = trace[:cut]
    before, source_moves, source_after = trace[cut]
    if counted_after(before, source_moves) != source_after:
        raise AssertionError("champion trace cannot be replayed")
    nominees = public_nominees(players, before, prefix)
    remaining = [list(h) for h in physical]
    for _, moves, _ in prefix:
        for seat, rank in moves:
            remaining[seat].remove(rank)
    if sum(before in h for h in remaining) not in (1,2):
        raise AssertionError("expected two remaining original target copies")
    if sum(h.count(before) for h in remaining) != 2:
        raise AssertionError("three rank copies/one public already spent violated")
    if any(len(h) < 2 for h in remaining):
        raise AssertionError("ineligible exhausted third-last hand")
    if tuple(s for s,_ in source_moves) != tuple(range(players)):
        raise AssertionError("one card from every active third-last player")
    diagnostics = {}
    for mode, nominated in nominees.items():
        altered = tuple((seat, mutex_action(tuple(remaining[seat]), choice,
                               seat, nominated, before))
                        for seat, choice in source_moves)
        if any(v not in remaining[s] for s,v in altered):
            raise AssertionError("shadow action nonphysical")
        owner_has = before in remaining[nominated]
        outcome = counted_after(before, altered)
        copies_played = sum(v == before for _,v in altered)
        if players in (5,6) and copies_played != int(owner_has):
            raise AssertionError("failed exact target mutex theorem")
        if copies_played > 1 and owner_has:
            raise AssertionError("owner cannot coincide with other target")
        # Count future-useful expenditure, not an invented whole-game value.
        future_source = sum(v > before for _,v in source_moves)
        future_altered = sum(v > before for _,v in altered)
        nonowner_future_cost = sum(
            int(source == before and next_rank > before)
            for (s,source),(_,next_rank) in zip(source_moves,altered)
            if s != nominated)
        diagnostics[mode] = {
            "owner_has_target": int(owner_has),
            "source_won": int(won),
            "target_unique": int(copies_played == 1),
            "target_absent": int(copies_played == 0),
            "target_collision": int(copies_played > 1),
            "immediate_advance_gained": int(outcome > source_after),
            "immediate_advance_lost": int(outcome < source_after),
            "future_expenditure_increased": int(future_altered > future_source),
            "future_expenditure_decreased": int(future_altered < future_source),
            "nonowner_forced_future": int(nonowner_future_cost > 0),
            "changed": int(altered != source_moves),
        }
    return diagnostics


def cohort(players, start, n=None):
    if players not in CUT or start not in SEEDS[players]:
        raise ValueError("unregistered H266 original cohort")
    n = SAMPLE[players] if n is None else n
    if not 1 <= n <= SAMPLE[players]:
        raise ValueError("must not silently expand or reuse a frozen sample")
    counts = Counter()
    witnesses = {}
    for k in range(n):
        seed = start + k
        physical = deal(players, Random(seed))
        if tuple(map(len,physical)) != SIZES[players]:
            raise AssertionError("nonstandard single-card geometry")
        won, trace = play(physical, champion_standard(players),
                          Random(seed + 10000000), trace=True, cards_per_turn=1)
        if (independent_replay(physical,trace) > 10) != won:
            raise AssertionError("independent original-deck replay failed")
        counts["source_games"] += 1
        counts["source_wins"] += int(won)
        diagnostics = observe(players,physical,trace,won,seed)
        if diagnostics is None:
            continue
        counts["triggered"] += 1
        counts["triggered_source_defeats"] += int(not won)
        for mode,d in diagnostics.items():
            for key,value in d.items():
                counts[mode+"__"+key] += value
                if not won:
                    counts[mode+"__losses__"+key] += value
            if d["immediate_advance_gained"]:
                witnesses.setdefault(mode+"_improved",seed)
            if d["immediate_advance_lost"]:
                witnesses.setdefault(mode+"_harmed",seed)
            if d["owner_has_target"] and not won:
                witnesses.setdefault(mode+"_defeated_holder",seed)
        if (k+1) % 100 == 0:
            print("H266_PROGRESS",players,start,k+1,flush=True)
    payload = {"players":players,"start":start,"games":n,
               "counts":dict(sorted(counts.items())),"witnesses":witnesses}
    print("H266_COMPLETE",json.dumps(payload,sort_keys=True),flush=True)
    return payload


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("n",nargs="?",type=int)
    args=parser.parse_args()
    cohort(args.players,args.start,args.n)
