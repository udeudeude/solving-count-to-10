"""H435: independent original source-byte, cut-math, physical and tamper audit.

Auditor reconstructs original deals ONLY to check frozen source outputs.
It is NOT a live game policy and uses no opponent hands in any legal strategy.
"""
import json
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h434_public_cut_chart_standard import H434CutChart

ARCHIVE = Path(__file__).with_name("H435_VERIFIED_H433_H434_ORIGINAL_RECORDS.json")
CUT = {4: 5, 5: 4, 6: 3}
ROUNDS = {4: 7, 5: 6, 6: 5}
STARTS = {
    "H433": {4: (20406340000, 20406341000),
             5: (20406350000, 20406351000),
             6: (20406360000, 20406361000)},
    "H434": {5: (20406450000, 20406451000),
             6: (20406460000, 20406461000)}
}
RUNS = {"H433": 48627434026, "H434": 48627756126}


def bits(s, length=300):
    b = bytes.fromhex(s)
    if len(b) != length or any(x not in (0, 1) for x in b):
        raise AssertionError("Invalid original binary per-deal evidence")
    return b


def paired(a, b):
    r = sum(x and not y for x, y in zip(a, b))
    l = sum(y and not x for x, y in zip(a, b))
    m = r + l
    p = min(1., 2 * sum(comb(m, k) for k in range(min(r, l) + 1)) / 2**m) if m else 1.
    return dict(rescues=r, regressions=l,
                delta_percentage_points=100 * (r-l) / len(b),
                exact_two_sided_p=p)


def validate_h433(e):
    if e["experiment"] != "H433" or e["games"] != 300:
        raise AssertionError("Unexpected H433 source")
    n, start = e["players"], e["start"]
    if n not in STARTS["H433"] or start not in STARTS["H433"][n]:
        raise AssertionError("Unexpected H433 block")
    f = {k: bits(v) for k, v in e["flags_hex"].items()}
    assert set(f) == {"champion", "oracle", "unique_cut", "multi_cut",
                      "singleton_tail", "singleton_obstructed"}
    packed = bytes.fromhex(e["absolute_cut_mask_u16_hex"])
    if len(packed) != 600:
        raise AssertionError("Missing 300 original 16-bit cut masks")
    masks = [int.from_bytes(packed[2*i:2*i+2], "little") for i in range(300)]
    c = Counter()
    for i, mask in enumerate(masks):
        champ, oracle = f["champion"][i], f["oracle"][i]
        k = mask.bit_count()
        if champ and not oracle:
            raise AssertionError("Source declares championship win impossible")
        if mask and not oracle:
            raise AssertionError("Winning cut not feasible")
        if f["unique_cut"][i] != int(k == 1) or f["multi_cut"][i] != int(k >= 2):
            raise AssertionError("Cut multiplicity bit corrupted")
        if f["singleton_obstructed"][i] and (
                not f["singleton_tail"][i] or oracle):
            raise AssertionError("Impossible singleton certificate inconsistent")
        if n == 4 and (f["singleton_tail"][i] or f["singleton_obstructed"][i]):
            raise AssertionError("Incorrectly applied 2-card theorem to FOUR")
        c["champion_wins"] += champ
        if oracle and not mask:
            c["early_victories"] += 1
        if mask:
            c["feasible_at_cut"] += 1
            c["cut_multiplicity_" + str(k)] += 1
        if not oracle:
            c["infeasible_at_cut"] += 1
        if oracle and not champ:
            c["hindsight_recoverable_loss"] += 1
        c["singleton_required_rank_states"] += f["singleton_tail"][i]
        c["disjoint_singleton_pair_intervals"] += f["singleton_obstructed"][i]
    for name, count in c.items():
        if e["results"].get(name, 0) != count:
            raise AssertionError(("H433 declared source count mismatch", name))
    for name, count in e["results"].items():
        if name.startswith("cut_multiplicity_") and c[name] != count:
            raise AssertionError("H433 unexpected cut category")
    if c["feasible_at_cut"] + c["infeasible_at_cut"] + c["early_victories"] != 300:
        raise AssertionError("H433 partition")
    return f, masks


def validate_h434(e):
    if e["experiment"] != "H434" or e["games"] != 300:
        raise AssertionError("Unexpected H434 source")
    n, start = e["players"], e["start"]
    if n not in STARTS["H434"] or start not in STARTS["H434"][n]:
        raise AssertionError("Unexpected H434 block")
    f = {k: bits(v) for k, v in e["flags_hex"].items()}
    assert set(f) == {"champion", "pair", "reserve",
                      "pair_changed", "reserve_changed"}
    for mode in ("champion", "pair", "reserve"):
        if sum(f[mode]) != e["wins"][mode]:
            raise AssertionError("Wrong H434 game-win tally")
    for mode in ("pair", "reserve"):
        if sum(f[mode + "_changed"]) != e["diagnostics"][mode+"_changed_deals"]:
            raise AssertionError("Wrong changed history flags")
        score = paired(f[mode], f["champion"])
        for key, calculated in score.items():
            observed = e["paired"][mode][key]
            if abs(calculated - observed) > 1e-12:
                raise AssertionError(("Wrong exact paired math", mode, key))
    return f


def independent_advance(t, plays):
    c = Counter(plays)
    while t <= 10 and c[t] == 1:
        t += 1
    return t


def independent_cut_mask(n, original, prefix):
    """Exhaustive independent direct terminal replay: not H433 cut_spectrum."""
    needed = prefix[-1][2]
    hands = [list(h) for h in original]
    for _before, moves, _after in prefix:
        for seat, rank in moves:
            hands[seat].remove(rank)
    cuts = set()
    for first in product(*(set(h) for h in hands)):
        rem = [list(h) for h in hands]
        for s, r in enumerate(first):
            rem[s].remove(r)
        new_target = independent_advance(needed, first)
        if new_target > 10:
            cuts.add(10)
            continue
        last = ([tuple(h[0] for h in rem)] if n in (5, 6)
                else product(*(set(h) for h in rem)))
        if any(independent_advance(new_target, row) > 10 for row in last):
            cuts.add(new_target-1)
    return sum(1 << x for x in cuts)


def sample_original(e, source):
    n, start = e["players"], e["start"]
    f = {k: bits(v) for k, v in e["flags_hex"].items()}
    indexes = {0, 1, 2, 17, 93, 211, 299}
    if source == "H433":
        for witness in e.get("examples", {}).values():
            if isinstance(witness, dict):
                seed = witness.get("seed", -1)
                if start <= seed < start + 300:
                    indexes.add(seed-start)
    else:
        for seed in e.get("first_witnesses", {}).values():
            if isinstance(seed, int) and start <= seed < start + 300:
                indexes.add(seed-start)
    for i in sorted(indexes):
        seed = start+i
        original = deal(n, Random(seed))
        assert Counter(v for h in original for v in h) == Counter({v:3 for v in range(1,11)})
        assert tuple(map(len, original)) == ((8,8,7,7) if n == 4
                                             else (30//n,)*n)
        policies = {"champion": champion_standard(n)}
        if source == "H434":
            policies.update(pair=H434CutChart(n, "pair"),
                            reserve=H434CutChart(n, "reserve"))
        histories = {}
        for mode, policy in policies.items():
            won, hist = play(original, policy, Random(seed + 10000000),
                             cards_per_turn=1, trace=True)
            if (independent_replay(original, hist) > 10) != won:
                raise AssertionError("Original deal physical replay failed")
            if not won and len(hist) != ROUNDS[n]:
                raise AssertionError("Invalid premature nonwinning stop")
            if any(tuple(seat for seat, _v in moves) != tuple(range(n))
                   for _t, moves, _new_t in hist):
                raise AssertionError("Missing attributable seat action")
            if int(won) != f[mode][i]:
                raise AssertionError(("Per-seed source winner corrupted", source, seed, mode))
            histories[mode] = hist
        if source == "H433":
            mask_bytes = bytes.fromhex(e["absolute_cut_mask_u16_hex"])
            mask = int.from_bytes(mask_bytes[i*2:i*2+2], "little")
            old = histories["champion"]
            actual = (0 if len(old) <= CUT[n]
                      else independent_cut_mask(n, original, old[:CUT[n]]))
            if actual != mask:
                raise AssertionError(("Original cut-mask source tampered", seed, actual, mask))
        else:
            for mode in ("pair", "reserve"):
                if histories[mode][:CUT[n]] != histories["champion"][:CUT[n]]:
                    raise AssertionError("Original champion opening changed")
                changed = int(histories[mode] != histories["champion"])
                if changed != f[mode + "_changed"][i]:
                    raise AssertionError(("Transcript flag corrupted", seed, mode))


def load(path=ARCHIVE):
    data = json.loads(Path(path).read_text())
    if data.get("source_runs") != RUNS:
        raise AssertionError("Incorrect original job identities")
    h433, h434 = data["H433"], data["H434"]
    if len(h433) != 6 or len(h434) != 4:
        raise AssertionError("All ten original job sources required")
    for kind, entries in (("H433", h433), ("H434", h434)):
        observed = [(e["players"],e["start"]) for e in entries]
        expected = [(n,s) for n,v in STARTS[kind].items() for s in v]
        if sorted(observed) != sorted(expected):
            raise AssertionError("Missing/duplicated original cohort")
    return h433, h434


def audit(path=ARCHIVE, physical=True):
    h433, h434 = load(path)
    for e in h433:validate_h433(e)
    for e in h434:validate_h434(e)
    if physical:
        for e in h433:sample_original(e, "H433")
        for e in h434:sample_original(e, "H434")
    return True


if __name__ == "__main__":
    print("H435_INDEPENDENT_ARCHIVE_PASS", audit())
