"""Outcome-gated FIVE H398-anchored exact *pointwise* terminal dominance.

A public four-round H396/H398 opening transcript and the known 30-card
physical prior define hypothetical hidden residual worlds. For each world,
reconstruct every seat's OWN fourth-row H398 shadow bit and fifth-row H398
action, including the legacy H216-or-H396 conditional fallback. Select at
most one PUBLIC seat whose private pair may switch only when that switch
cannot turn ANY compatible H398 win into a loss. Strictly require at least
one hypothetical rescue. No actual opponent's hand is ever used by an
acting player. The sixth row is forced; FOUR and SIX are not modified.

Prospectively frozen in CAMPAIGN_SHADOW_DOMINANCE_FROZEN.md.
"""
import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from functools import lru_cache
from math import factorial, prod, comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from final_round_reservation import independent_replay
from game import deal, play
from h186_count_certificate_standard import CountCertificateCharter
from h216_five_portfolio import H216FivePortfolio
from h396_five_early_window import H396Opening, H396Five, h396_plan, MODE
from h398_five_shadow_insurance import H398ShadowFive

STARTS = (20713120000, 20713130000)
GAMES = 25
CAP = 5000


def _advance(target, played):
    tally = Counter(played)
    while target <= 10 and tally[target] == 1:
        target += 1
    return target


def terminal_win(target, pairs, actions):
    """Independent actual TWO simultaneous rows, no postdeal communication."""
    remaining = []
    for hand, choice in zip(pairs, actions):
        cards = list(hand)
        cards.remove(choice)
        assert len(cards) == 1
        remaining.append(cards[0])
    return _advance(_advance(target, actions), remaining) > 10


def _original_h398_action(public, seat, pair):
    """Reconstruct a H398 seat's OWN fourth-round memory from its own pair.

    The original pre-fourth hand is the observed fourth play plus this pair.
    Every fact used is public or would be in the specified seat's hand.
    """
    fourth_play = dict(public[3][1])[seat]
    before = tuple(sorted(pair + (fourth_play,)))
    baseline_fourth = CountCertificateCharter(5, MODE)(
        before, public[3][0], public[:3], seat, Random(0))
    changed = baseline_fourth != fourth_play
    target = public[-1][2]
    if not changed:
        try:
            result = H216FivePortfolio()(pair, target, public, seat, Random(0))
            assert result in pair
            return result
        except (AssertionError, ValueError):
            pass
    result = H396Five("bayes")(pair, target, public, seat, Random(0))
    assert result in pair
    return result


@lru_cache(maxsize=128)
def dominance_plan(public):
    """Publicly computable counterfactual actions and immutable summary.

    On a large posterior return no modification. A positive guarantee is
    pointwise over ALL original physical deals compatible with the actual
    attributable prefix, not merely expected-payoff positive.
    """
    public = tuple(public)
    if (len(public) != 4 or any(
            tuple(s for s, _v in moves) != (0, 1, 2, 3, 4)
            for _before, moves, _after in public)):
        raise ValueError("four original attributable FIVE rounds required")
    target = public[-1][2]
    shown = Counter(v for _t, moves, _u in public for _s, v in moves)
    left = tuple(3 - shown[v] for v in range(1, 11))
    if min(left) < 0 or sum(left) != 10:
        raise ValueError("not a physical original FIVE residual")
    if target > 10:
        return {}, (0, 0, 0, 0, 0, -1, "already_won")

    candidate_pool = [v for v in range(1, 11) for _ in range(left[v-1])]
    pairs = candidate_pairs(candidate_pool)
    prior = [Counter(v for _t, moves, _u in public for s, v in moves
                     if s == seat) for seat in range(5)]
    opening = H396Opening()
    options = []
    weights = []
    for seat in range(5):
        allowed = tuple(p for p in pairs
                        if prior_play_compatible(opening, p, public, seat))
        if not allowed:
            raise AssertionError(("H398 exact posterior empty support", seat))
        options.append(allowed)
        weights.append({
            p: prod(factorial(prior[seat][v] + p.count(v))
                    for v in range(1, 11))
            for p in allowed
        })

    @lru_cache(maxsize=None)
    def count_worlds(seat, available):
        if seat == 5:
            return int(not any(available))
        n = 0
        for a, b in options[seat]:
            if available[a-1] < (2 if a == b else 1) or available[b-1] < 1:
                continue
            nxt = list(available)
            nxt[a-1] -= 1
            nxt[b-1] -= 1
            n += count_worlds(seat+1, tuple(nxt))
        return n

    nworlds = count_worlds(0, left)
    if nworlds == 0:
        raise AssertionError("actual H398 public history impossible")
    if nworlds > CAP:
        return {}, (nworlds, 0, 0, 0, 0, -1, "cap_fallback")

    # Exact initial 30-card physical-deal conditional likelihood.
    original_unit = 6**10
    actions = [{p: _original_h398_action(public, s, p) for p in options[s]}
               for s in range(5)]
    safe = defaultdict(bool)
    rescue = defaultdict(int)
    loss = defaultdict(int)
    worlds = []
    picked = []

    def enumerate_worlds(seat, available, denominator):
        if seat == 5:
            if any(available):
                raise AssertionError("unallocated physical cards")
            if original_unit % denominator:
                raise AssertionError("noninteger original-deal weight")
            hands = tuple(picked)
            wt = original_unit // denominator
            chosen = tuple(actions[s][hands[s]] for s in range(5))
            base = terminal_win(target, hands, chosen)
            worlds.append((hands, wt, base, chosen))
            for s in range(5):
                pair = hands[s]
                if pair[0] == pair[1]:
                    continue
                alternate = pair[1] if chosen[s] == pair[0] else pair[0]
                changed = list(chosen)
                changed[s] = alternate
                after = terminal_win(target, hands, changed)
                key = (s, pair)
                if base and not after:
                    loss[key] += wt
                elif after and not base:
                    rescue[key] += wt
            return
        for pair in options[seat]:
            a, b = pair
            if available[a-1] < (2 if a == b else 1) or available[b-1] < 1:
                continue
            nxt = list(available)
            nxt[a-1] -= 1
            nxt[b-1] -= 1
            picked.append(pair)
            enumerate_worlds(seat+1, tuple(nxt),
                             denominator * weights[seat][pair])
            picked.pop()

    enumerate_worlds(0, left, 1)
    if len(worlds) != nworlds:
        raise AssertionError("miscounted physical-world support")
    mass = sum(w[1] for w in worlds)
    old_score = sum(wt for _h, wt, won, _a in worlds if won)
    choices = {}
    for seat in range(5):
        row = {pair: (pair[1] if actions[seat][pair] == pair[0] else pair[0])
               for pair in options[seat]
               if pair[0] != pair[1]
               and loss[(seat, pair)] == 0 and rescue[(seat, pair)] > 0}
        if row:
            choices[seat] = row
    if not choices:
        return {}, (nworlds, mass, old_score, old_score, 0, -1, "no_dominance")

    chosen_seat = max(choices, key=lambda s:
                      (sum(rescue[(s, p)] for p in choices[s]), -s))
    table = {chosen_seat: choices[chosen_seat]}
    new_score = old_score
    changed_types = 0
    for hands, wt, base, moves in worlds:
        pair = hands[chosen_seat]
        if pair in table[chosen_seat]:
            changed_types += 1
            new = list(moves)
            new[chosen_seat] = table[chosen_seat][pair]
            updated = terminal_win(target, hands, new)
            assert updated >= base, "POINTWISE SAFETY VIOLATION"
            new_score += wt * (int(updated)-int(base))
    assert new_score > old_score
    assert changed_types > 0
    # Check original physical prior against independently existing H396.
    _other, info = h396_plan(public)
    if info[-1] == "exact_original_posterior":
        assert info[0] == nworlds and info[1] == mass, (
            "H396 independent physical original prior disagrees", info, nworlds, mass)
    return table, (nworlds, mass, old_score, new_score,
                   len(table[chosen_seat]), chosen_seat, "certified_dominance")


@dataclass
class H398DominanceFive:
    shadow: H398ShadowFive = field(default_factory=H398ShadowFive)
    def __call__(self, hand, target, history, seat, rng):
        baseline = self.shadow(hand, target, history, seat, rng)
        if len(history) != 4 or len(hand) != 2:
            return baseline
        prescriptions, _info = dominance_plan(tuple(history))
        alternative = prescriptions.get(seat, {}).get(tuple(sorted(hand)))
        if alternative is None:
            return baseline
        assert alternative in hand and alternative != baseline
        return alternative


def _exact_p(rescues, losses):
    n = rescues + losses
    if not n:
        return 1.0
    return min(1., 2*sum(comb(n,k) for k in range(min(rescues,losses)+1))/2**n)


def cohort(start, games=GAMES):
    if start not in STARTS or not 1 <= games <= GAMES:
        raise ValueError("prospectively frozen original-deal seeds and limits")
    flags = {"H398": bytearray(games), "dominance": bytearray(games)}
    first = {}
    diagnostics = Counter()
    for k in range(games):
        seed = start + k
        initial = deal(5, Random(seed))
        assert tuple(map(len, initial)) == (6,)*5
        histories = {}
        for name, protocol in (
            ("H398", H398ShadowFive()),
            ("dominance", H398DominanceFive()),
        ):
            won, hist = play(initial, protocol, Random(seed+10000000),
                             trace=True, cards_per_turn=1)
            flags[name][k] = int(won)
            histories[name] = hist
            assert (independent_replay(initial, hist)>10) == won
            assert all(tuple(s for s, _v in moves) == tuple(range(5))
                       for _before, moves, _after in hist)
            assert won or len(hist) == 6
        assert histories["dominance"][:4] == histories["H398"][:4]
        if len(histories["H398"]) > 4:
            _, info = dominance_plan(histories["H398"][:4])
            diagnostics[info[-1]] += 1
            if info[-1] == "certified_dominance":
                diagnostics["exact_gain_mass"] += info[3]-info[2]
                diagnostics["strict_certified"] += 1
                first.setdefault("certified", seed)
        if histories["dominance"] != histories["H398"]:
            diagnostics["changed_actual_game"] += 1
            first.setdefault("changed", seed)
        if flags["H398"][k] and not flags["dominance"][k]:
            raise AssertionError(("pointwise H398 nonregression broken", seed))
        if flags["dominance"][k] and not flags["H398"][k]:
            first.setdefault("rescue", seed)
    r = sum(x and not y for x,y in zip(flags["dominance"], flags["H398"]))
    l = sum(y and not x for x,y in zip(flags["dominance"], flags["H398"]))
    out = dict(start=start, games=games, wins={k:sum(v) for k,v in flags.items()},
               flags_hex={k:bytes(v).hex() for k,v in flags.items()},
               rescues=r, regressions=l, exact_p=_exact_p(r,l),
               diagnostics=dict(diagnostics), witnesses=first)
    print("CAMPAIGN_DOMINANCE_COMPLETE "+json.dumps(out,sort_keys=True), flush=True)
    return out


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,required=True)
    ap.add_argument("--games",type=int,default=GAMES)
    args=ap.parse_args()
    cohort(args.start,args.games)
