"""H322: independent temporal failure census on frozen FOUR/FIVE/SIX complete games.

Never feeds opponent cards or future outcomes to playable policies. Offline
reconstruction sees the entire original physical deal solely for verification.
No strategy optimization; no championship holdouts.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h317_six_rank_firewall import H317CoherentSix
from h318_five_rank_firewall import H318CoherentFive
from h319_four_rank_firewall import H319CoherentFour
from standard_champions import champion_standard

STARTS = {
    4: (3421040000, 3422040000),
    5: (3421050000, 3422050000),
    6: (3421060000, 3422060000),
}
SIZES = {4: (8,8,7,7), 5: (6,)*5, 6: (5,)*6}
CUTOFF = {4: 6, 5: 4, 6: 3}
MODES = ("low", "duplicate_cyclic")
GAMES = 300


def policies(players):
    if players not in STARTS:
        raise ValueError("Only primary STANDARD counts")
    alt = {4:H319CoherentFour, 5:H318CoherentFive, 6:H317CoherentSix}[players]
    return {"champion": champion_standard(players),
            **{mode: alt(mode) for mode in MODES}}


def exact_p(a, b):
    n = a+b
    if not n:
        return 1.0
    return min(1., 2*sum(comb(n,j) for j in range(min(a,b)+1))/2**n)


def first_fatal(spent, after, in_round):
    """Earliest still-required exhausted rank and independent death mechanism."""
    if after > 10:
        return None
    lost = [rank for rank in range(after, 11) if spent[rank] == 3]
    if not lost:
        return None
    rank = lost[0]
    copies_now = in_round[rank]
    if copies_now not in (1, 2, 3):
        raise AssertionError("A needed rank was exhausted in an earlier round")
    return rank, ("one_last", "two_together", "three_together")[copies_now-1]


def examine(hands, trace, won):
    """Physically replay trace without relying on simulator's target updates."""
    players = len(hands)
    remaining = [Counter(hand) for hand in hands]
    spent = Counter()
    target = 1
    first_death = None
    afters = []
    min_needed = []
    states = []
    for index, (before, moves, after) in enumerate(trace):
        if before != target:
            raise AssertionError("Public before-target mismatch")
        active = tuple(s for s, h in enumerate(hands) if index < len(h))
        if tuple(s for s, _ in moves) != active:
            raise AssertionError("Missing, duplicated or inactive simultaneous seat")
        one_round = Counter()
        for seat, value in moves:
            if remaining[seat][value] < 1:
                raise AssertionError("Replay revealed an unheld private card")
            remaining[seat][value] -= 1
            spent[value] += 1
            one_round[value] += 1
        calculated = before
        while calculated <= 10 and one_round[calculated] == 1:
            calculated += 1
        if calculated != after:
            raise AssertionError("Bad independently computed rank transition")
        target = after
        afters.append(after)
        available = [3-spent[r] for r in range(after,11)]
        min_needed.append(min(available) if available else 3)
        states.append(tuple(available))
        if first_death is None:
            lost = first_fatal(spent, after, one_round)
            if lost is not None:
                first_death = (index+1, *lost)
    if (target > 10) != won:
        raise AssertionError("Incompatible outcome and independently reconstructed target")
    if not won and any(any(c.values()) for c in remaining):
        raise AssertionError("A losing original game ended before spending all cards")
    if won and first_death is not None:
        raise AssertionError("A physically doomed trajectory claimed victory")
    if not won and first_death is None:
        raise AssertionError("An exhausted losing game lacks a fatal needed rank")
    if not trace or len(trace) > max(map(len,hands)):
        raise AssertionError("Unexpected original-game length")
    return {"death":first_death, "afters":tuple(afters), "min_needed":tuple(min_needed),
            "future_states":tuple(states), "win":bool(won)}


def at_round(info, round_number):
    """A victory already achieved before this round remains target 11."""
    seq = info["afters"]
    if len(seq) < round_number:
        if not info["win"]:
            raise AssertionError("Early game termination without victory")
        return seq[-1]
    return seq[round_number-1]


def death_by(info, cutoff):
    d = info["death"]
    return d is not None and d[0] <= cutoff


def cohort(players, start, games=GAMES):
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("Frozen H322 original STANDARD count/seed only")
    if not 2 <= games <= GAMES:
        raise ValueError("Frozen sample size")
    strategies=policies(players)
    raw={label:Counter() for label in strategies}
    paired={mode:Counter() for mode in MODES}
    witnesses={mode:{} for mode in MODES}
    for j in range(games):
        seed=start+j
        physical=deal(players,Random(seed))
        if tuple(map(len,physical)) != SIZES[players] or Counter(
                v for h in physical for v in h) != Counter({v:3 for v in range(1,11)}):
            raise AssertionError("Not original shuffled thirty-card STANDARD deal")
        results={}
        for label, strategy in strategies.items():
            won, trace = play(physical, strategy, Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            if (independent_replay(physical,trace)>10) != won:
                raise AssertionError("External independent original-card replay disagreed")
            info=examine(physical,trace,won)
            results[label]=info
            s=raw[label]
            s["wins"] += int(won)
            s["first_unique"] += int(trace[0][2]>1)
            s["first_through_three"] += int(trace[0][2]>3)
            for r in range(1,CUTOFF[players]+1):
                s["sum_target_after_"+str(r)] += at_round(info,r)
                s["alive_after_"+str(r)] += int(not death_by(info,r))
            if info["death"] is None:
                s["never_doomed"] += 1
            else:
                rd, rank, mechanism = info["death"]
                s["first_doom_round_"+str(rd)] += 1
                s["first_doom_rank_"+str(rank)] += 1
                s["first_doom_"+mechanism] += 1
                if rd <= CUTOFF[players]:
                    s["dead_by_cutoff"] += 1
            if j==0:
                # Assert read-only checking does not mutate the input deal.
                assert sum(map(len,physical))==30
        base=results["champion"]
        for mode in MODES:
            new=results[mode]
            s=paired[mode]
            first_delta=at_round(new,1)-at_round(base,1)
            category="ahead" if first_delta>0 else ("behind" if first_delta<0 else "equal")
            outcome=("rescue" if new["win"] and not base["win"] else
                     "regression" if base["win"] and not new["win"] else
                     "both_win" if new["win"] else "both_lose")
            key="first_"+category+"_final_"+outcome
            s[key]+=1
            s["rescue"]+=int(outcome=="rescue")
            s["regression"]+=int(outcome=="regression")
            s["first_ahead"]+=int(first_delta>0)
            s["first_behind"]+=int(first_delta<0)
            s["first_tied"]+=int(first_delta==0)
            s["candidate_cutoff_death_only"]+=int(
                death_by(new,CUTOFF[players]) and not death_by(base,CUTOFF[players]))
            s["champion_cutoff_death_only"]+=int(
                death_by(base,CUTOFF[players]) and not death_by(new,CUTOFF[players]))
            s["candidate_first_ahead_then_cutoff_death_only"]+=int(
                first_delta>0 and death_by(new,CUTOFF[players]) and
                not death_by(base,CUTOFF[players]))
            if category=="ahead" and outcome=="regression":
                witnesses[mode].setdefault("early_lead_but_loses",seed)
            if category=="behind" and outcome=="rescue":
                witnesses[mode].setdefault("early_lag_but_wins",seed)
            if outcome in ("rescue","regression"):
                witnesses[mode].setdefault(outcome,seed)
        if (j+1)%50==0:
            print("H322_PROGRESS",players,start,j+1,flush=True)
    for mode in MODES:
        s=paired[mode]
        if s["first_ahead"]+s["first_behind"]+s["first_tied"]!=games:
            raise AssertionError("Opening relation does not partition matched deals")
        if sum(v for k,v in s.items() if k.startswith("first_") and "_final_" in k)!=games:
            raise AssertionError("Outcome-opening cross-table not exhaustive")
        if s["rescue"]-s["regression"]!=raw[mode]["wins"]-raw["champion"]["wins"]:
            raise AssertionError("Paired outcomes inconsistent with raw wins")
    for label in strategies:
        s=raw[label]
        if s["wins"]+sum(v for k,v in s.items() if k.startswith("first_doom_round_"))!=games:
            raise AssertionError("Victory and first physical deaths not exhaustive")
        if s["dead_by_cutoff"]!=games-s["alive_after_"+str(CUTOFF[players])]:
            raise AssertionError("Fatal prefix count differs from survivor count")
    result={
        "players":players,"start":start,"games":games,
        "original_physical_replay_all_games":True,
        "cutoff_round":CUTOFF[players],
        "counts":{k:dict(sorted(v.items())) for k,v in raw.items()},
        "paired":{k:dict(sorted(v.items())) for k,v in paired.items()},
        "exact_p":{mode:exact_p(paired[mode]["rescue"],paired[mode]["regression"])
                   for mode in MODES},
        "witness_seeds":witnesses,
        "scope":"EXPLORATORY ORIGINAL WHOLE-GAME DIAGNOSTIC, NO NEW CHAMPION OR HOLDOUT",
    }
    print("H322_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=tuple(STARTS))
    parser.add_argument("start",type=int)
    parser.add_argument("games",type=int,nargs="?",default=GAMES)
    a=parser.parse_args()
    cohort(a.players,a.start,a.games)
