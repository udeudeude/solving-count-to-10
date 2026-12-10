"""H444: public-only surplus predictor of physically hidden temporal-cut flexibility.

Previously VERIFIED H443 literal 1,800 original-game cut/winner flags are
mirrored from genuine champion replays. True cut masks appear ONLY as labels
for OFFLINE scoring and NEVER enter the public predictor.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h433_temporal_cut_spectrum_standard import CUT, ROUNDS
from standard_champions import champion_standard

ARCHIVE = Path(__file__).with_name("H443_CAPTURED_H442_ORIGINAL_RECORDS.json")
STARTS = {4: (20406640000, 20406641000),
          5: (20406650000, 20406651000),
          6: (20406660000, 20406661000)}
N = 300


def public_surplus(prefix):
    """Compute from PUBLIC attributed rows only. No own or foreign hidden hand."""
    if not prefix:
        raise ValueError("need visible public prefix")
    target = prefix[-1][2]
    if not 1 <= target <= 10:
        raise ValueError("no unfinished final two-round game")
    shown = Counter(v for _before, moves, _after in prefix
                    for _seat, v in moves)
    if any(n > 3 or n < 0 for n in shown.values()):
        raise ValueError("not an original three-copy deck")
    extinct = sum(shown[v] == 3 for v in range(target, 11))
    spare = sum(max(0, 2 - shown[v]) for v in range(target, 11))
    extra_rank_count = sum(shown[v] <= 1 for v in range(target, 11))
    singleton_rank_count = sum(shown[v] == 2 for v in range(target, 11))
    # Every component is a deterministic function of PUBLIC rows and target.
    return dict(target=target, spare=spare, extinct=extinct,
                extra_rank_count=extra_rank_count,
                singleton_rank_count=singleton_rank_count)


def decoded_flags(record):
    flags = {}
    for key in ("champion", "oracle", "unique", "multiple", "early"):
        data = bytes.fromhex(record["flags_hex"][key])
        if len(data) != N or set(data) - {0, 1}:
            raise AssertionError(("invalid independently captured source", key))
        flags[key] = data
    data = bytes.fromhex(record["absolute_cut_mask_u16_hex"])
    if len(data) != 2 * N:
        raise AssertionError("truncated cut source")
    masks = [int.from_bytes(data[2*i:2*i+2], "little") for i in range(N)]
    return flags, masks


def ordinal_within_target_auc(rows, outcome):
    """Exact Mann-Whitney pair comparison inside each public TARGET stratum.

    A value of 0.5 means no discriminatory ordering. 1 means all positives
    have greater surplus than all negatives; 0 means inverse ordering.
    """
    groups = defaultdict(list)
    for row in rows:
        groups[row["target"]].append(row)
    winning = ties = pairs = 0
    per_target = []
    for target, group in sorted(groups.items()):
        positive = Counter(r["spare"] for r in group if r[outcome] == 1)
        negative = Counter(r["spare"] for r in group if r[outcome] == 0)
        good = equal = total = 0
        for a, acount in positive.items():
            for b, bcount in negative.items():
                weight = acount * bcount
                total += weight
                if a > b:
                    good += weight
                elif a == b:
                    equal += weight
        if total:
            per_target.append(dict(target=target, pairs=total,
                                   auc=(good + equal/2)/total))
        winning += good
        ties += equal
        pairs += total
    return dict(auc=None if not pairs else (winning + ties/2)/pairs,
                pairs=pairs, ties=ties, strata=len(per_target),
                per_target=per_target)


def cohort(players, start):
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("only original independently verified H442 seed blocks")
    archive = json.loads(ARCHIVE.read_text())
    if archive["experiment"] != "H443" or archive["source_run_id"] != 48651798948:
        raise AssertionError("wrong archive lineage")
    rec = next(r for r in archive["records"]
               if r["players"] == players and r["start"] == start)
    if rec["games"] != N:
        raise AssertionError("wrong source length")
    flags, masks = decoded_flags(rec)
    rows = []
    early = 0
    for i in range(N):
        seed = start + i
        hands = deal(players, Random(seed))
        won, history = play(hands, champion_standard(players),
                            Random(seed + 10000000), trace=True,
                            cards_per_turn=1)
        if int(won) != flags["champion"][i]:
            raise AssertionError(("original winner mismatch", seed))
        if (independent_replay(hands, history) > 10) != won:
            raise AssertionError(("physical result mismatch", seed))
        if len(history) > ROUNDS[players]:
            raise AssertionError(("invented extra original round", seed))
        if any(tuple(seat for seat, _v in moves) != tuple(range(players))
               for _before, moves, _after in history):
            raise AssertionError(("missing public attribution", seed))
        if len(history) <= CUT[players]:
            if not won or not flags["early"][i] or masks[i]:
                raise AssertionError(("early source mismatch", seed))
            early += 1
            continue
        if flags["early"][i]:
            raise AssertionError(("spurious early flag", seed))
        # Signal input ends BEFORE last two decisions. No source labels,
        # true opponent residuals, or later public actions are passed in.
        predictor = public_surplus(history[:CUT[players]])
        mask = masks[i]
        oracle = int(bool(mask))
        unique = int(mask.bit_count() == 1)
        multiple = int(mask.bit_count() > 1)
        if (oracle, unique, multiple) != (flags["oracle"][i],
                                         flags["unique"][i],
                                         flags["multiple"][i]):
            raise AssertionError(("cut classification mismatch", seed))
        if int(won) > oracle:
            raise AssertionError(("actual victory without physical cut", seed))
        rows.append(dict(seed=seed, **predictor, champion=int(won),
                         oracle=oracle, unique=unique, multiple=multiple))
    feasible = [row for row in rows if row["oracle"]]
    # Do not control for the outcome-dependent cut itself in the predictor.
    result = dict(experiment="H444", players=players, start=start,
                  original_games=N, early=early, positions=len(rows),
                  feasible=len(feasible), unique=sum(r["unique"] for r in rows),
                  multiple=sum(r["multiple"] for r in rows),
                  champion_wins=sum(r["champion"] for r in rows)+early,
                  publicly_extinct=sum(r["extinct"] > 0 for r in rows),
                  spare_histogram=dict(sorted(Counter(r["spare"] for r in rows).items())),
                  target_histogram=dict(sorted(Counter(r["target"] for r in rows).items())),
                  feasible_auc=ordinal_within_target_auc(rows, "oracle"),
                  multi_vs_unique_auc=ordinal_within_target_auc(feasible, "multiple"),
                  victory_given_feasible_auc=ordinal_within_target_auc(feasible, "champion"),
                  all_300_genuine_games_independently_replayed=True,
                  caveat="Exploratory reused H442 seeds; no legal action change, no confirmatory inference.")
    print("H444_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, required=True, choices=(4,5,6))
    parser.add_argument("--start", type=int, required=True)
    args = parser.parse_args()
    cohort(args.players, args.start)
