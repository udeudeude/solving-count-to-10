"""H620: prospective public-history full-game payoff router, original STANDARD 4/5/6.

Train only on previously exposed development deal outcomes. At live play
a shared preagreed route uses attributable PUBLIC past plays, target and seat
(no deal seed or opponent cards). FOUR switches at penultimate round between
H384 and explicitly policy-conditioned H609 alternatives.
"""
import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h609_public_parity_turnstile import H609ParityTempo, paired
from h611_weighted_holder_atlas import (
    CAP, GAMES as MASK_GAMES, STARTS as MASK_STARTS,
    LearnedTurnstile, masks_from_train, observe, public_source,
)
from h614_pooled_obsolete_original import ObsoleteOnlyGlobal

TRAIN = {
    4: ((20609040000, 60), (20609040100, 60)),
    5: ((20614050000, 200), (20614150000, 200)),
    6: ((20614060000, 200), (20614160000, 200)),
}
EVAL = {
    4: (20620040000, 20620140000),
    5: (20620050000, 20620150000),
    6: (20620060000, 20620160000),
}
EVAL_GAMES = 150
ARMS = {
    4: ("champion", "suppress", "turnstile"),
    5: ("champion", "suppress", "turnstile", "source", "global", "obsolete"),
    6: ("champion", "suppress", "turnstile", "source", "global", "obsolete"),
}


def public_key(n, prefix):
    """Exactly six possible public features; no hand, seat hand, seed or future."""
    if n not in CAP or len(prefix) != CAP[n] - 2:
        return None
    target = prefix[-1][2]
    if not 1 <= target <= 10:
        return None
    if any(tuple(s for s, _ in row) != tuple(range(n))
           for _before, row, _after in prefix):
        raise ValueError("not a full attributable original-standard prefix")
    source = public_source(prefix, target)
    if source is None:
        return None
    band = 0 if target <= 4 else 1 if target <= 7 else 2
    return "band%d_source%d" % (band, source % 2)


def seed_partition_assertions():
    all_training = set()
    all_test = set()
    for n in CAP:
        train = set()
        for start, length in TRAIN[n]:
            group = set(range(start, start + length))
            assert not (train & group)
            train.update(group)
        test = set(range(EVAL[n][0], EVAL[n][0] + EVAL_GAMES))
        test2 = set(range(EVAL[n][1], EVAL[n][1] + EVAL_GAMES))
        assert not (test & test2)
        test.update(test2)
        assert not (train & test)
        all_training.update(train)
        all_test.update(test)
    assert not (all_training & all_test)
    return True


def training_masks(n):
    """Masks are trained on H611's SEPARATE, already-exposed original deals."""
    if n == 4:
        return None
    events, _status, _wins = observe(n, MASK_STARTS[n][0], MASK_GAMES)
    global_mask, by_source = masks_from_train(n, events)
    return (global_mask, by_source)


def build_arms(n, masks):
    policies = {
        "champion": champion_standard(n),
        "suppress": H609ParityTempo(n, "suppress"),
        "turnstile": H609ParityTempo(n, "turnstile"),
    }
    if n != 4:
        global_mask, sources = masks
        policies["source"] = LearnedTurnstile(n, sources)
        policies["global"] = LearnedTurnstile(n, (global_mask,) * n)
        policies["obsolete"] = ObsoleteOnlyGlobal(n, global_mask)
    assert tuple(policies.keys()) == ARMS[n]
    return policies


def fit_route(n, records):
    """Train only aggregate PUBLIC-key to fixed-arm full-game utilities.

    A legal arm is deployed when it has >= 2 rescues and >= 2 net wins
    over champion in a bucket containing >= 12 training original deals.
    The candidate ordering is frozen; no per-seed lookup is retained.
    """
    groups = defaultdict(list)
    for key, flags in records:
        if set(flags) != set(ARMS[n]):
            raise ValueError("missing frozen complete-arm game outcomes")
        groups[key].append(flags)
    route = {}
    audit = {}
    for key in sorted(groups, key=lambda z: "" if z is None else z):
        cases = groups[key]
        champion = [int(x["champion"]) for x in cases]
        scores = {}
        for arm in ARMS[n]:
            flags = [int(x[arm]) for x in cases]
            scores[arm] = dict(
                wins=sum(flags),
                rescues=sum(a and not b for a, b in zip(flags, champion)),
                regressions=sum(b and not a for a, b in zip(flags, champion)),
            )
        best_arm = "champion"
        best_delta = 0
        if key is not None and len(cases) >= 12:
            for arm in ARMS[n][1:]:
                discord = scores[arm]
                delta = discord["rescues"] - discord["regressions"]
                if discord["rescues"] >= 2 and delta >= 2 and delta > best_delta:
                    best_arm, best_delta = arm, delta
            if best_arm != "champion":
                route[key] = best_arm
        audit[str(key)] = dict(n=len(cases), selected=best_arm, scores=scores)
    return route, audit


def fit_on_prior_development(n, masks):
    if n not in CAP:
        raise ValueError("FOUR/FIVE/SIX only")
    records = []
    samples = []
    for start, games in TRAIN[n]:
        tally = Counter()
        for k in range(games):
            seed = start + k
            hands = deal(n, Random(seed))
            arms = build_arms(n, masks)
            wins, traces = {}, {}
            for name in ARMS[n]:
                won, hist = play(hands, arms[name], Random(seed + 10000000),
                                 trace=True, cards_per_turn=1)
                assert (independent_replay(hands, hist) > 10) == won
                assert len(hist) <= CAP[n]
                wins[name], traces[name] = int(won), hist
                tally[name] += int(won)
            champion_history = traces["champion"]
            prefix = champion_history[: CAP[n] - 2]
            for name in ARMS[n][1:]:
                assert traces[name][: CAP[n] - 2] == prefix, (n, seed, name)
            key = public_key(n, prefix)
            records.append((key, wins))
            if (k + 1) % 50 == 0:
                print("H620_TRAIN_PROGRESS", n, start, k + 1, flush=True)
        samples.append(dict(start=start, games=games, wins=dict(tally)))
    route, by_key = fit_route(n, records)
    return route, dict(blocks=samples, buckets=by_key, route=route,
                       n_train=len(records))


@dataclass
class PublicHistoryRouter:
    players: int
    route: dict
    masks: object = None
    arms: dict = field(init=False, repr=False)

    def __post_init__(self):
        if self.players not in CAP:
            raise ValueError("FOUR/FIVE/SIX only")
        if any(key not in ("band%d_source%d" % (b, s)
                           for b in range(3) for s in range(2))
               or arm not in ARMS[self.players][1:]
               for key, arm in self.route.items()):
            raise ValueError("route must map public keys to registered arms")
        self.arms = build_arms(self.players, self.masks)

    def selected(self, history):
        prefix = tuple(history[: CAP[self.players] - 2])
        key = public_key(self.players, prefix)
        return self.route.get(key, "champion")

    def __call__(self, hand, target, history, seat, rng):
        # All early choices are exactly incumbent choices; the routing
        # prefix is immutable from the penultimate through the last round.
        mode = self.selected(history)
        return self.arms[mode](hand, target, history, seat, rng)


def eval_block(n, start, games, route, masks):
    if start not in EVAL[n] or not 2 <= games <= EVAL_GAMES:
        raise ValueError("only predeclared fresh H620 evaluation blocks")
    flags = {"champion": bytearray(games), "router": bytearray(games)}
    selected, changed, example = Counter(), 0, {}
    for k in range(games):
        seed = start + k
        hands = deal(n, Random(seed))
        assert tuple(map(len, hands)) == (
            (8, 8, 7, 7) if n == 4 else (30 // n,) * n)
        assert Counter(v for h in hands for v in h) == Counter(
            {v: 3 for v in range(1, 11)})
        old, h0 = play(hands, champion_standard(n),
                       Random(seed + 10000000), trace=True, cards_per_turn=1)
        router = PublicHistoryRouter(n, route, masks)
        new, h1 = play(hands, router, Random(seed + 10000000),
                       trace=True, cards_per_turn=1)
        for win, hist in ((old, h0), (new, h1)):
            assert (independent_replay(hands, hist) > 10) == win
            assert len(hist) <= CAP[n]
            assert win or len(hist) == CAP[n]
            assert all(tuple(s for s, _ in moves) == tuple(range(n))
                       for _, moves, _ in hist)
        assert h0[: CAP[n] - 2] == h1[: CAP[n] - 2], (n, seed)
        prefix = h0[: CAP[n] - 2]
        arm = router.selected(prefix)
        selected[arm] += 1
        if h0 != h1:
            changed += 1
            example.setdefault("changed", seed)
        flags["champion"][k], flags["router"][k] = int(old), int(new)
        if new and not old:
            example.setdefault("rescue", seed)
        if old and not new:
            example.setdefault("regression", seed)
        if (k + 1) % 30 == 0:
            print("H620_EVAL_PROGRESS", n, start, k + 1, flush=True)
    old, new = flags["champion"], flags["router"]
    result = dict(n=n, start=start, games=games,
                  champion_wins=sum(old), router_wins=sum(new),
                  paired=paired(new, old),
                  flags_hex={x:bytes(f).hex() for x,f in flags.items()},
                  public_arm_selections=dict(selected),
                  changed_public_transcripts=changed,
                  examples=example,
                  exact_physical_replay=True)
    print("H620_EVAL " + json.dumps(result, sort_keys=True), flush=True)
    return result


def study(n, block=2, games=EVAL_GAMES):
    seed_partition_assertions()
    if n not in CAP or block not in (0, 1, 2):
        raise ValueError("registered original counts/blocks only")
    masks = training_masks(n)
    route, training = fit_on_prior_development(n, masks)
    result = dict(experiment="H620", n=n,
                  masks=None if masks is None else dict(
                      pooled=masks[0], source=list(masks[1])),
                  training=training,
                  evaluation=[eval_block(n, EVAL[n][j], games, route, masks)
                              for j in ((0, 1) if block == 2 else (block,))],
                  rule="A public route, shared by every seat and fixed before the penultimate row",
                  limits="Development comparison, not promotion; no virgin holdouts or hidden-hand access")
    print("H620_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--players", type=int, choices=(4, 5, 6), required=True)
    p.add_argument("--block", type=int, choices=(0, 1, 2), default=2)
    p.add_argument("--games", type=int, default=EVAL_GAMES)
    a = p.parse_args()
    study(a.players, a.block, a.games)
