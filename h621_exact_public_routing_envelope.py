"""H621 exact finite-development-sample ceiling for H620 public-key arm routers.

Only an offline analysis of ALREADY EXPOSED original-deal training outcomes.
Assumptions: all registered arms produce the same champion prefix before the
penultimate row (independently source-asserted in H620), a deterministic
common router selects one arm for a key, and the selected arm is used
unchanged through the terminal row. No hidden-hand in the LIVE selector.
"""
import argparse
import json
from pathlib import Path
from itertools import product

from h620_public_history_router import ARMS


def exact_envelope(n, archive):
    if n not in (4, 5, 6):
        raise ValueError("STANDARD counts only")
    if archive["extracted_unmodified"]["n"] != n:
        raise ValueError("mismatched original-source archive")
    dataset = archive["extracted_unmodified"]["training"]
    buckets = dataset["buckets"]
    allowed = ARMS[n]
    base = 0
    best = 0
    chosen = {}
    details = {}
    for key in sorted(buckets):
        row = buckets[key]
        count = row["n"]
        if count <= 0 or not isinstance(count, int):
            raise ValueError("invalid bucket sample size")
        scores = row["scores"]
        if set(scores) != set(allowed):
            raise ValueError("missing candidate payoff")
        values = {arm: scores[arm]["wins"] for arm in allowed}
        if any(not isinstance(w, int) or w < 0 or w > count for w in values.values()):
            raise ValueError("invalid full-game winner count")
        if key == "None" and len(set(values.values())) != 1:
            raise AssertionError("ineligible arms cannot differ before routing")
        winners = max(values.values())
        arm = next(a for a in allowed if values[a] == winners)
        chosen[key] = arm
        base += values["champion"]
        best += winners
        details[key] = dict(n=count, champion=values["champion"],
                            best=winners, best_arm=arm,
                            arm_deltas={name:v-values["champion"]
                                        for name,v in values.items()})
    expected = {a:sum(block["wins"][a] for block in dataset["blocks"])
                for a in allowed}
    computed = {a:sum(x["scores"][a]["wins"] for x in buckets.values())
                for a in allowed}
    if expected != computed or base != expected["champion"]:
        raise AssertionError("source blocks and exact score buckets disagree")
    if sum(row["n"] for row in buckets.values()) != dataset["n_train"]:
        raise AssertionError("training partition not exhaustive")
    ineligible = buckets.get("None", {"n":0, "scores":{"champion":{"wins":0}}})
    ineligible_losses = ineligible["n"] - ineligible["scores"]["champion"]["wins"]
    eligible_games = dataset["n_train"] - ineligible["n"]
    eligible_losses = (dataset["n_train"] - base) - ineligible_losses
    if eligible_losses < 0 or eligible_losses > eligible_games:
        raise AssertionError("inconsistent eligible original-game outcomes")
    return dict(players=n, train_games=dataset["n_train"], champion_wins=base,
                eligible_games=eligible_games, eligible_champion_losses=eligible_losses,
                immutable_ineligible_champion_losses=ineligible_losses,
                unrealistic_all_eligible_rescued_ceiling=base+eligible_losses,
                public_bucket_oracle_wins=best, in_sample_gain=best-base,
                total_possible_six_key_maps=len(allowed)**6,
                best_arm_by_public_key=chosen, details=details,
                scope="exact *in-sample* ceiling for 6-key constant-arm maps,"
                      " not an oracle for novel policies, private hands or new deals")


def brute_force_small(groups, arms):
    """Skeptical independent exhaustive enumeration of tiny routing tables."""
    best = -1
    for mapping in product(arms, repeat=len(groups)):
        score = sum(group[choice] for group, choice in zip(groups, mapping))
        best = max(best, score)
    return best


def main(players):
    all_results = []
    for n in players:
        path = Path("H620_CAPTURED_ORIGINAL_%s.json" %
                    {4:"FOUR",5:"FIVE",6:"SIX"}[n])
        archive = json.loads(path.read_text())
        all_results.append(exact_envelope(n, archive))
    result = {"experiment":"H621", "original_verified_source":True,
              "variants":all_results}
    print("H621_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--players", nargs="+", type=int,
                   choices=(4,5,6), default=[4,5,6])
    parsed = a.parse_args()
    main(parsed.players)
