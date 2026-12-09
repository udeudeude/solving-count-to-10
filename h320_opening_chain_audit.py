"""H320: paired original-deck opening-chain diagnosis for STANDARD 4/5/6.

This is an opening-only causal *mechanism screening* experiment. It does not
estimate complete-game wins or use opponent hands in any live policy decision.
Each actual 30-card deal is observed solely by the offline diagnostics.
"""
import argparse
import json
from collections import Counter, defaultdict
from random import Random

from game import deal
from h317_six_rank_firewall import H317Opening
from h318_five_rank_firewall import H318Opening
from h319_four_rank_firewall import H319Opening
from standard_champions import champion_standard

HAND_SIZES = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}
STARTS = {4: (3321040000, 3322040000),
          5: (3321050000, 3322050000),
          6: (3321060000, 3322060000)}
GAMES = 10000
MODES = ("low", "duplicate_cyclic")
LABELS = ("champion",) + MODES


def policies(players):
    if players not in HAND_SIZES:
        raise ValueError("original STANDARD FOUR/FIVE/SIX only")
    family = {4: H319Opening, 5: H318Opening, 6: H317Opening}[players]
    return {"champion": champion_standard(players),
            **{mode: family(mode) for mode in MODES}}


def one_round(hands, policy, rng):
    """One legal simultaneous round, matching game.play semantics exactly."""
    chosen = tuple(policy(tuple(hand), 1, (), seat, rng)
                   for seat, hand in enumerate(hands))
    if any(chosen[s] not in hands[s] for s in range(len(hands))):
        raise AssertionError("policy illegally chose an absent private card")
    counts = Counter(chosen)
    after = 1
    while after <= 10 and counts[after] == 1:
        after += 1
    return chosen, counts, after


def audit(players, start, games=GAMES):
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("Only prospectively registered all-count blocks")
    if not 2 <= games <= GAMES:
        raise ValueError("Invalid frozen development sample size")
    candidates = policies(players)
    measurements = {name: Counter() for name in LABELS}
    pairs = {mode: Counter() for mode in MODES}
    witnesses = {mode: {} for mode in MODES}
    for i in range(games):
        seed = start + i
        hands = deal(players, Random(seed))
        if tuple(map(len, hands)) != HAND_SIZES[players]:
            raise AssertionError("Nonoriginal physical unequal/equal deal")
        if Counter(v for h in hands for v in h) != Counter({r:3 for r in range(1,11)}):
            raise AssertionError("Not the original thirty-card deck")
        rounds = {}
        for name in LABELS:
            cards, counts, after = one_round(
                hands, candidates[name], Random(seed + 10000000))
            rounds[name] = (cards, counts, after)
            stats = measurements[name]
            stats["rank1_unique"] += (counts[1] == 1)
            stats["rank1_triple"] += (counts[1] == 3)
            stats["future_triple"] += any(counts[r] == 3 for r in range(2,11))
            stats["any_triple"] += any(counts[r] == 3 for r in range(1,11))
            stats["immediate_progress_cards"] += after - 1
            # Tail-sum identity: E[progress] = sum of chain probabilities.
            for k in range(1,11):
                stats["chain_1_to_"+str(k)] += after > k
            for k in range(1,11):
                stats["unique_rank_"+str(k)] += counts[k] == 1
                stats["triple_rank_"+str(k)] += counts[k] == 3
            stats["post_target_"+str(after)] += 1
        incumbent = rounds["champion"]
        for mode in MODES:
            altered = rounds[mode]
            stat = pairs[mode]
            stat["any_card_changed"] += altered[0] != incumbent[0]
            stat["rank1_unique_same"] += ((altered[1][1]==1) ==
                                          (incumbent[1][1]==1))
            stat["rank1_unique_champion_only"] += (
                incumbent[1][1]==1 and altered[1][1]!=1)
            stat["rank1_unique_candidate_only"] += (
                incumbent[1][1]!=1 and altered[1][1]==1)
            stat["progress_candidate_only"] += altered[2] > incumbent[2]
            stat["progress_champion_only"] += altered[2] < incumbent[2]
            stat["progress_tied"] += altered[2] == incumbent[2]
            stat["first_rank_tied_but_progress_candidate_more"] += (
                (altered[1][1]==1)==(incumbent[1][1]==1) and
                altered[2]>incumbent[2])
            stat["first_rank_tied_but_progress_champion_more"] += (
                (altered[1][1]==1)==(incumbent[1][1]==1) and
                altered[2]<incumbent[2])
            for key, predicate in (
                ("first_divergence", altered[0] != incumbent[0]),
                ("candidate_more", altered[2] > incumbent[2]),
                ("champion_more", altered[2] < incumbent[2]),
                ("same_one_but_champion_more",
                 (altered[1][1]==1)==(incumbent[1][1]==1) and
                 altered[2]<incumbent[2]),
                ("candidate_avoids_triple", 
                 any(incumbent[1][r]==3 for r in range(1,11)) and
                 not any(altered[1][r]==3 for r in range(1,11))),
                ("candidate_introduces_triple",
                 not any(incumbent[1][r]==3 for r in range(1,11)) and
                 any(altered[1][r]==3 for r in range(1,11))),
            ):
                if predicate and key not in witnesses[mode]:
                    witnesses[mode][key] = {
                        "seed": seed, "champion_cards": list(incumbent[0]),
                        "alternative_cards": list(altered[0]),
                        "champion_after": incumbent[2],
                        "alternative_after": altered[2],
                    }
        if (i+1) % 5000 == 0:
            print("H320_PROGRESS",players,start,i+1,flush=True)
    for name in LABELS:
        stat=measurements[name]
        if stat["immediate_progress_cards"] != sum(
            stat["chain_1_to_"+str(k)] for k in range(1,11)):
            raise AssertionError("Tail-sum opening-chain identity failed")
        if stat["rank1_unique"] != stat["chain_1_to_1"]:
            raise AssertionError("Unique first target/progress mismatch")
    for mode in MODES:
        stat=pairs[mode]
        if stat["progress_candidate_only"]+stat["progress_champion_only"]+stat["progress_tied"] != games:
            raise AssertionError("Paired progress decomposition failed")
        if stat["rank1_unique_champion_only"]-stat["rank1_unique_candidate_only"] != (
            measurements["champion"]["rank1_unique"]-measurements[mode]["rank1_unique"]):
            raise AssertionError("Rank-one paired decomposition failed")
    result = {
        "players":players, "start":start, "games":games,
        "measures":{label: dict(sorted(measurements[label].items())) for label in LABELS},
        "paired":{mode: dict(sorted(pairs[mode].items())) for mode in MODES},
        "witnesses": witnesses,
        "scope":"OPENING ONLY: no game-winning or champion inference",
        "original_physical_deck":True, "standard_one_card_simultaneous":True,
        "holdouts_consumed":False,
    }
    print("H320_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=tuple(STARTS))
    p.add_argument("start",type=int)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    a = p.parse_args()
    audit(a.players,a.start,a.games)
