"""H136 matched champion success against omniscient physical ceiling.
OFFLINE AUDITOR ONLY. Hidden hands are not passed into a live policy.
"""
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import CUT, common_prefix, omniscient_two_rounds, missing_rank_certificate
from standard_champions import champion_standard, pre_h141_five, pre_h154_four

def first_public_dead_rank(history):
    """Earliest public round exhausting an unpassed rank (round, rank)."""
    used = Counter()
    for r, (_, plays, after) in enumerate(history, 1):
        used.update(v for _, v in plays)
        if after <= 10:
            dead = [x for x in range(after, 11) if used[x] == 3]
            if dead:
                return r, min(dead)
    return None

def inspect_deal(players, seed, audit=False):
    hands = deal(players, Random(seed))
    won, trace = play(hands, (pre_h141_five() if players==5 else
                             pre_h154_four() if players==4 else champion_standard(6)),
                      Random(seed+10000000), cards_per_turn=1, trace=True)
    target, prefix, residual = common_prefix(hands, players, seed)
    assert trace[:len(prefix)] == prefix, ("opening mismatch", players, seed)
    # Early success terminates source play before the nominal cutoff; residual
    # hands can then contain more than two cards. The oracle returns True.
    assert target > 10 or max(map(len, residual)) <= 2
    feasible = omniscient_two_rounds(target, residual)
    assert not won or feasible, ("champion beats omniscient oracle", seed)
    dead = first_public_dead_rank(prefix)
    assert bool(dead) == missing_rank_certificate(target, prefix), seed
    assert not dead or not feasible, seed
    if audit:
        assert (independent_replay(hands, trace) > 10) == won, seed
        assert target > 10 or len(prefix) == CUT[players], seed
    return won, feasible, target > 10, dead

def cohort(players, start, n, audit=30):
    if players not in CUT or n < 2 or not 0 <= audit <= n:
        raise ValueError("FOUR/FIVE/SIX one-card STANDARD only")
    c, witnesses = Counter(), {}
    for i in range(n):
        seed = start + i
        won, feasible, early, dead = inspect_deal(players, seed, i < audit)
        c["deals"] += 1
        c["champion_wins"] += int(won)
        c["omniscient_wins"] += int(feasible)
        c["already_won_by_cutoff"] += int(early)
        c["physically_impossible"] += int(not feasible)
        c["feasible_champion_losses"] += int(feasible and not won)
        c["late_champion_wins"] += int(won and not early)
        if not feasible:
            witnesses.setdefault("physically_impossible", seed)
        if feasible and not won:
            witnesses.setdefault("feasible_but_champion_lost", seed)
        if dead:
            rnd, rank = dead
            c["first_public_death_round_"+str(rnd)] += 1
            c["first_public_death_rank_"+str(rank)] += 1
            witnesses.setdefault("public_dead_rank", seed)
        elif not feasible:
            c["impossible_without_public_dead_rank"] += 1
            witnesses.setdefault("nontrivial_impossible", seed)
        else:
            c["no_public_dead_rank_and_feasible"] += 1
        if (i+1) % 500 == 0:
            print("H136_PROGRESS", players, start, i+1,
                  c["champion_wins"], c["omniscient_wins"], flush=True)
    assert c["champion_wins"] + c["feasible_champion_losses"] == c["omniscient_wins"]
    assert c["physically_impossible"] + c["omniscient_wins"] == n
    assert c["physically_impossible"] == (
        c["impossible_without_public_dead_rank"] +
        sum(v for k,v in c.items() if k.startswith("first_public_death_round_")))
    q = c["feasible_champion_losses"]/n
    c["matched_gap_pp"] = round(100*q, 5)
    c["matched_gap_half95_pp"] = round(196*(q*(1-q)/n)**0.5, 5)
    denom = c["omniscient_wins"] - c["already_won_by_cutoff"]
    c["late_conversion_pct"] = round(100*c["late_champion_wins"]/max(1,denom), 5)
    print("H136_RESULT", players, start, n, dict(c),
          "witnesses", witnesses, flush=True)
    return c

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4,5,6))
    p.add_argument("start", type=int)
    p.add_argument("count", type=int)
    p.add_argument("--audit", type=int, default=30)
    a = p.parse_args()
    cohort(a.players, a.start, a.count, a.audit)
