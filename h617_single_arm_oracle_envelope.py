"""H617: exact, retrospective original-deal single-arm rescue envelope.

Each of the five H614 policies is an already independently physically replayed
COMPLETE-game strategy. This script studies a hypothetical hindsight selector
that chooses ONE of those five whole strategies per deal. It is NOT a legal
distributed player, not a general upper bound on newly constructed hybrids,
and not a sampled validation of a trained selector.
"""
import itertools
import json
from pathlib import Path

ARMS = ("champion", "source", "global", "obsolete_only", "parity")
CHALLENGERS = ARMS[1:]
SEED_BLOCKS = {5:(20614050000,20614150000),
               6:(20614060000,20614160000)}


def blocks(count):
    if count == 5:
        archive = json.loads(Path("H614_CAPTURED_VERIFIED_FOUR_FIVE.json").read_text())
        assert archive["study"] == "H614"
        records = next(j["source_results"] for j in archive["source_job_records"]
                       if j["variant"] == "FIVE")
        return [r["tested_blocks"][0] for r in records]
    if count == 6:
        archive = json.loads(Path("H614_CAPTURED_VERIFIED_SIX.json").read_text())
        assert archive["job_conclusion"] == "success"
        return [r["tested_blocks"][0] for r in archive["studies"]]
    raise ValueError("original FIVE and SIX live complete-game data only")


def flags(block, arm):
    study = block["full_game"]
    assert study is not None and study["independent_physical_replay"] is True
    raw = bytes.fromhex(study["flags_hex"][arm])
    assert len(raw) == block["n_deals"] == 200
    assert set(raw).issubset({0,1})
    assert sum(raw) == study["wins"][arm]
    return list(raw)


def analyze(count):
    bs = blocks(count)
    assert tuple(b["seed_start"] for b in bs) == SEED_BLOCKS[count]
    f = {arm: sum((flags(b,arm) for b in bs), []) for arm in ARMS}
    n = len(f["champion"])
    assert n == 400 and all(len(a) == n for a in f.values())
    first = bs[0]["seed_start"]
    second = bs[1]["seed_start"]

    # Independent binomial discordances and full archived source pair checks.
    for k, b in enumerate(bs):
        for arm in CHALLENGERS:
            x, y = f[arm][200*k:200*(k+1)], f["champion"][200*k:200*(k+1)]
            rescue = sum(a == 1 and c == 0 for a,c in zip(x,y))
            regress = sum(a == 0 and c == 1 for a,c in zip(x,y))
            declared = b["full_game"]["paired_vs_champion"][arm]
            assert (rescue,regress)==(declared["rescues"], declared["regressions"])

    rescue_map={}
    unique_to={a:[] for a in CHALLENGERS}
    for i in range(n):
        if f["champion"][i]:
            continue
        winners=[a for a in CHALLENGERS if f[a][i]]
        if not winners:
            continue
        seed=(first+i) if i<200 else (second+i-200)
        rescue_map[seed]=winners
        if len(winners)==1:
            unique_to[winners[0]].append(seed)

    # Exact set-cover, among only the four pre-existing challenger policies.
    covers=[]
    for size in range(5):
        for candidate in itertools.combinations(CHALLENGERS,size):
            if all(any(a in winners for a in candidate)
                   for winners in rescue_map.values()):
                covers.append(candidate)
        if covers:
            break

    champion_wins=sum(f["champion"])
    oracle_wins=sum(any(f[a][i] for a in ARMS) for i in range(n))
    assert oracle_wins == champion_wins + len(rescue_map)
    return {
        "experiment":"H617 retrospective single-arm oracle envelope",
        "players":count, "n_original_development_deals":n,
        "seed_blocks":list(SEED_BLOCKS[count]),
        "observed_wins":{a:sum(f[a]) for a in ARMS},
        "hindsight_single_arm_oracle_wins":oracle_wins,
        "max_additional_rescues_in_this_frozen_portfolio":len(rescue_map),
        "best_subset_size":len(covers[0]),
        "all_minimum_rescue_covers":[list(c) for c in covers],
        "rescues_by_arm":{
            a:sum(a in acts for acts in rescue_map.values())
            for a in CHALLENGERS
        },
        "exclusive_rescues_by_arm":unique_to,
        "all_champion_loss_rescues":{str(seed):v for seed,v in rescue_map.items()},
        "warning":(
            "Oracle sees the actual outcomes and is ILLEGAL as a live policy. "
            "This is an exact descriptive maximum for selecting ONE of five "
            "already-run complete-game policies for each of these 400 deals, "
            "not a population upper bound, not a bound on hybrids, not an "
            "independent holdout or evidence of achievable oracle gain.")
    }


if __name__=="__main__":
    for players in (5,6):
        print("H617_COMPLETE "+json.dumps(analyze(players),sort_keys=True),flush=True)
