"""H615: selected original STANDARD holder-pair information in public emitter.

Separate DIAGNOSTIC, not a legal policy or championship test. Train on H611's
fixed previously published TRAIN only; score preexisting H614 original deals.
The true private holder pair is used strictly offline for proper-score audit.
"""
import argparse
import json
import math
from collections import Counter
from itertools import combinations

from h611_weighted_holder_atlas import CAP, STARTS, observe, physical_baseline
from h614_pooled_obsolete_original import BLOCKS, GAMES


def models(n, train, alpha=20):
    if n not in CAP or alpha <= 0:
        raise ValueError("STANDARD and positive fixed shrinkage required")
    edges = list(combinations(range(n), 2))
    total = Counter(tuple(sorted((a, b))) for source, a, b, target, seed in train)
    K = len(edges)
    global_p = {e: (total[e] + 1)/(len(train) + K) for e in edges}
    source_n = Counter(s for s, *_ in train)
    local = {(s, e): 0 for s in range(n) for e in edges}
    for s, a, b, target, seed in train:
        local[(s, tuple(sorted((a, b))))] += 1

    physical = {}
    for s in range(n):
        slots = physical_baseline(n, s)["slots"]
        weights = {e: slots[e[0]]*slots[e[1]] for e in edges}
        z = sum(weights.values())
        physical[s] = {e: weights[e]/z for e in edges}

    return {
        "global": {s: dict(global_p) for s in range(n)},
        "source_flat": {
            s: {e: (local[(s, e)] + 1)/(source_n[s] + K) for e in edges}
            for s in range(n)
        },
        "source_shrink20": {
            s: {e: (local[(s, e)] + alpha*global_p[e])/(source_n[s] + alpha)
                for e in edges} for s in range(n)
        },
        "physical_exposure": physical,
        "uniform": {s: {e: 1/K for e in edges} for s in range(n)},
    }


def score(n, events, predictor):
    if not events:
        return {"events": 0, "mean_logloss_nats": None, "mean_brier": None}
    ll, bs = 0., 0.
    for source, a, b, target, seed in events:
        true_edge = tuple(sorted((a, b)))
        pred = predictor[source]
        assert abs(sum(pred.values())-1) < 1e-10
        p = pred[true_edge]
        assert p > 0
        ll -= math.log(p)
        bs += sum((v-int(e == true_edge))**2 for e,v in pred.items())
    return {"events": len(events), "mean_logloss_nats": ll/len(events),
            "mean_brier": bs/len(events)}


def paired_gain(events, base, alt):
    """Positive means alt model predicts actual paired holders better."""
    if not events:
        return dict(n=0,mean_gain_nats=None,se=None,normal_95=None)
    diffs = []
    for s, a, b, target, seed in events:
        e = tuple(sorted((a, b)))
        diffs.append(math.log(alt[s][e]/base[s][e]))
    mean = sum(diffs)/len(diffs)
    sd = (sum((v-mean)**2 for v in diffs)/(len(diffs)-1))**0.5 if len(diffs)>1 else 0
    se = sd/len(diffs)**0.5
    return dict(n=len(diffs), mean_gain_nats=mean, se=se,
                normal_95=[mean-1.96*se,mean+1.96*se])


def study(n):
    if n not in (4,5,6):
        raise ValueError("FOUR/FIVE/SIX only")
    train, train_status, wins = observe(n, STARTS[n][0], GAMES)
    tests = []
    for start in BLOCKS[n]:
        events, status, wins = observe(n, start, GAMES)
        tests.append(dict(start=start, events=events, status=status,
                          champion_wins=wins))
    assert {e[-1] for e in train}.isdisjoint(
        e[-1] for b in tests for e in b["events"])
    assert not ({e[-1] for e in tests[0]["events"]} &
                {e[-1] for e in tests[1]["events"]})
    m = models(n, train)
    all_test=[e for b in tests for e in b["events"]]
    modes=("global", "source_flat", "source_shrink20",
           "physical_exposure", "uniform")
    result=dict(
        experiment="H615 posthoc heldout proper-score diagnostic",
        count=n, train_events=len(train),
        train_per_source=[sum(e[0]==s for e in train) for s in range(n)],
        development_seed_blocks=list(BLOCKS[n]),
        test_split_events_per_block=[len(b["events"]) for b in tests],
        champion_observation_wins=[b["champion_wins"] for b in tests],
        scored_models={k:score(n, all_test, m[k]) for k in modes},
        source_vs_global={
            k:paired_gain(all_test, m["global"], m[k])
            for k in modes if k!="global"
        },
        per_block=[{
            "seed_start":b["start"],
            "status":b["status"],
            "scores":{k:score(n, b["events"], m[k]) for k in modes}
        } for b in tests],
        limits=("No legal live strategy tested in H615; actual holder pairs "
                "only offline. H614 seed results were already partially known "
                "when this proper-score diagnostic was designed. Normal "
                "intervals descriptive; no general-game probability claim.")
    )
    print("H615_COMPLETE " + json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    v=p.parse_args()
    study(v.players)
