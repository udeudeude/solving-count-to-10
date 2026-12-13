"""H624 target-conditioned hypergraph-cut audit of the H623 original sites.

The PRIVATE residual hand is used only by this OFFLINE auditor, never passed to
a live player's opponent or a public decoder. This tests possible local binary
symbol coverage, NOT an implemented signal or a game-winning strategy.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

ARCHIVE = "H623_CAPTURED_VERIFIED_OBSOLETE_ALPHABET.json"
CAP = {4: 7, 5: 6, 6: 5}
BLOCKS = {4: (20627000000, 20627100000),
          5: (20628000000, 20628100000),
          6: (20629000000, 20629100000)}
GAMES = 150
MASKS = range(256)  # Rank 1 forced to color zero, 2..9 choose eight bits.
PARITY = sum(1 << (rank - 2) for rank in (2, 4, 6, 8))


def bit(rank, mask):
    if not 1 <= rank <= 9 or not 0 <= mask < 256:
        raise ValueError((rank, mask))
    return 0 if rank == 1 else (mask >> (rank - 2)) & 1


def split(support, mask):
    """Two distinct rank colors among an already-obsolete private support."""
    return bool(support) and any(bit(v, mask) for v in support) and any(
        not bit(v, mask) for v in support)


def best_mask(supports):
    """Exact maximum hyperedge cut, with deterministic smallest-mask tie break.

    Input supports may repeat: every original player-round is one observation.
    """
    weights = Counter(tuple(sorted(s)) for s in supports)
    if not weights:
        return PARITY, 0
    best, best_score = 0, -1
    for mask in MASKS:
        score = sum(w for s, w in weights.items() if split(s, mask))
        if score > best_score:
            best, best_score = mask, score
    return best, best_score


def original_sites(n, seed):
    """Independently reconstruct H623's registered original champion hand path."""
    original = deal(n, Random(seed))
    assert tuple(map(len, original)) == (
        (8, 8, 7, 7) if n == 4 else (30 // n,) * n)
    assert Counter(v for h in original for v in h) == Counter(
        {v: 3 for v in range(1, 11)})
    won, history = play(original, champion_standard(n), Random(seed + 10000000),
                        cards_per_turn=1, trace=True)
    assert (independent_replay(original, history) > 10) == won
    assert len(history) <= CAP[n] and (won or len(history) == CAP[n])
    residual = [list(h) for h in original]
    observed = []
    alphabet = Counter()
    target_site_count = 0
    for r, (before, row, after) in enumerate(history):
        assert tuple(s for s, _ in row) == tuple(range(n))
        for seat, value in row:
            hand = residual[seat]
            assert value in hand
            if r < CAP[n] - 2 and before >= 3 and value < before:
                support = tuple(sorted({v for v in hand if v < before}))
                if len(support) >= 2:
                    assert all(1 <= v <= 9 and v < before for v in support)
                    assert value in support
                    holder = before in hand
                    target_site_count += holder
                    alphabet[len(support)] += 1
                    observed.append(dict(
                        seed=seed, round=r + 1, seat=seat,
                        target=before, baseline=value,
                        support=support, target_holder=bool(holder)))
            hand.remove(value)
        # Reconstruct the progress without relying upon the champion's return.
        multiplicity = Counter(v for _seat, v in row)
        expected = before
        while expected <= 10 and multiplicity[expected] == 1:
            expected += 1
        assert expected == after
    if not won and n == 4:
        assert tuple(map(len, residual)) == (1, 1, 0, 0)
    return bool(won), observed, alphabet, target_site_count


def measured(sites, mask_fn):
    covered = 0
    holder_covered = 0
    holder_total = 0
    by_target = defaultdict(lambda: [0, 0])
    for s in sites:
        mask = mask_fn(s["target"])
        ok = split(s["support"], mask)
        covered += ok
        holder_total += s["target_holder"]
        holder_covered += ok and s["target_holder"]
        by_target[str(s["target"])][0] += 1
        by_target[str(s["target"])][1] += ok
    return dict(sites=len(sites),covered=covered,
                percentage=round(100 * covered / len(sites), 4)
                if sites else None,
                target_holder_sites=holder_total,
                target_holder_covered=holder_covered,
                by_target={k: v for k, v in sorted(
                    by_target.items(), key=lambda item: int(item[0]))})


def reconstruct_block(n, block, expected):
    assert block == expected["start"]
    assert expected["games"] == GAMES
    assert expected["complete_physical_replay"]
    actual = Counter()
    alphabet = Counter()
    flags = {x: bytearray() for x in ("win", "site", "target_site")}
    sites = []
    for i in range(GAMES):
        won, here, sizes, target_sites = original_sites(n, block + i)
        actual["games"] += 1
        actual["wins"] += won
        actual["losses"] += not won
        actual["sites"] += len(here)
        actual["target_sites"] += target_sites
        actual["games_with_site"] += bool(here)
        actual["games_with_target_site"] += bool(target_sites)
        actual["losing_games_with_site"] += bool(here) and not won
        actual["losing_games_with_target_site"] += bool(target_sites) and not won
        alphabet.update(sizes)
        flags["win"].append(int(won))
        flags["site"].append(int(bool(here)))
        flags["target_site"].append(int(bool(target_sites)))
        sites.extend(here)
        if (i + 1) % 50 == 0:
            print("H624_REPLAY", n, block, i + 1, flush=True)
    assert dict(actual) == expected["totals"], (
        "H623 registered full-game physical totals disagree", n, block,
        dict(actual), expected["totals"])
    assert {str(k): v for k, v in alphabet.items()} == expected["alphabet_sizes"]
    assert {k: bytes(v).hex() for k, v in flags.items()} == expected["flags_hex"]
    return sites


def study(n):
    if n not in BLOCKS:
        raise ValueError("four/five/six STANDARD only")
    archive = json.loads(Path(ARCHIVE).read_text())
    entry = next(x for x in archive["entries"] if x["players"] == n)
    assert tuple(b["start"] for b in entry["blocks"]) == BLOCKS[n]
    train, test = (reconstruct_block(n, b, e)
                   for b, e in zip(BLOCKS[n], entry["blocks"]))
    assert all(len(s["support"]) >= 2 for s in train + test)
    global_mask, global_score = best_mask(s["support"] for s in train)
    targets = sorted({s["target"] for s in train})
    target_masks = {}
    target_scores = {}
    for target in targets:
        mask, score = best_mask(s["support"] for s in train
                                if s["target"] == target)
        target_masks[target] = mask
        target_scores[target] = score
    def adapted(t):
        return target_masks.get(t, PARITY)
    arms = {"parity": lambda t: PARITY,
            "global": lambda t: global_mask,
            "adaptive": adapted}
    evaluations = {
        label: {arm: measured(sites, fn) for arm, fn in arms.items()}
        for label, sites in (("train", train), ("holdout", test))
    }
    # Explicit exact maximum checks for both frozen learned policies.
    assert evaluations["train"]["global"]["covered"] == global_score
    assert evaluations["train"]["adaptive"]["covered"] == sum(
        target_scores.values())
    assert evaluations["train"]["adaptive"]["covered"] >= global_score
    assert evaluations["train"]["global"]["covered"] >= (
        evaluations["train"]["parity"]["covered"])
    witness = next((dict(site=s, global_mask=global_mask,
                         adaptive_mask=adapted(s["target"]),
                         global_available=split(s["support"], global_mask),
                         adaptive_available=split(s["support"], adapted(s["target"])))
                    for s in test
                    if split(s["support"], global_mask) !=
                    split(s["support"], adapted(s["target"]))), None)
    result = dict(experiment="H624", players=n,
                  original_physical_replay=True, H623_per_game_flags_verified=True,
                  train_start=BLOCKS[n][0], holdout_start=BLOCKS[n][1],
                  games_per_cohort=GAMES, train_masks={
                      "parity":PARITY,"global":global_mask,
                      "public_target_adaptive":{str(k):v for k,v in sorted(
                          target_masks.items())}},
                  evaluation=evaluations, first_test_disagreement=witness,
                  important_limitation="Retrospective private-support color separability only; NOT a decodable live channel, altered policy, or independent winning-strategy trial")
    print("H624_COMPLETE " + json.dumps(result, sort_keys=True), flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players", type=int, nargs="+", choices=(4, 5, 6),
                        default=[4, 5, 6])
    for n in parser.parse_args().players:
        study(n)
