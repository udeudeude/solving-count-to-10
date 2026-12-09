"""H305: extend H223's sound doomed-future-rank certificate to EARLY turns.

The first diverging move from an incumbent is certified to destroy its last
future-rank card uncounted. Hence any original-incumbent win cannot regress.
All live choices use only own hand and attributable public history.
"""
import argparse
import json
from collections import Counter
from functools import lru_cache
from math import comb
from random import Random

from game import deal, play
from h223_certified_veto_standard import certified_doomed
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h303_terminal_oracle_gap import CUT

SIZES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}
STARTS = {4:(2404300400,2405300400), 5:(2404300500,2405300500),
          6:(2404300600,2405300600)}
GAMES = 300
MODES = ("obsolete", "frontier")


@lru_cache(maxsize=3)
def incumbent(players):
    return champion_standard(players)


@lru_cache(maxsize=3)
def safe_nonbayesian_reference(players):
    if players == 4:
        from h262_public_ten_mutex import H262Opening
        return H262Opening()
    if players == 5:
        from h186_count_certificate_standard import CountCertificateCharter
        return CountCertificateCharter(5, "count_rotate_certificate")
    if players == 6:
        from standard_champions import pre_h191_standard
        return pre_h191_standard(6)
    raise ValueError("Only FOUR/FIVE/SIX")


def active_count(players, history):
    return sum(n > len(history) for n in SIZES[players])


def chosen_alternative(hand, target, history, original, players, mode):
    """A legal own-hand and public-history-only alternative to known fatal y."""
    if mode not in MODES:
        raise ValueError("Unknown preagreed alternative mode")
    active = active_count(players, history)
    certificate = certified_doomed(hand, target, history, original, active)
    if certificate is None:
        return original
    choices = sorted(set(hand) - {original})
    if not choices:
        return original
    safe = [v for v in choices
            if certified_doomed(hand, target, history, v, active) is None]
    if safe:
        choices = safe
    used = Counter(v for _, moves, _ in history for _, v in moves)
    if mode == "obsolete":
        key = lambda v: (0 if v < target else 1 if v > target else 2,
                         -(3-used[v]), abs(v-target), v)
    else:
        key = lambda v: (0 if v == target else 1 if v > target else 2,
                         abs(v-target), -(3-used[v]), v)
    return min(choices, key=key)


class H305EarlyCertifiedVeto:
    def __init__(self, players, mode):
        if players not in CUT or mode not in MODES:
            raise ValueError("Only 4/5/6 STANDARD and registered modes")
        self.players, self.mode = players, mode

    def __call__(self, hand, target, history, seat, rng):
        if not hand:
            raise ValueError("Inactive seat")
        try:
            proposed = incumbent(self.players)(hand, target, history, seat, rng)
        except (AssertionError, ValueError):
            # An early H305 deviation may create a public transcript that
            # the champion's OLD opening model assigns zero likelihood.
            # This fallback sees no hidden hand, and cannot invalidate the
            # earliest-divergence nonregression proof.
            if len(history) < CUT[self.players]:
                raise
            proposed = safe_nonbayesian_reference(self.players)(
                hand, target, history, seat, rng)
        if proposed not in hand:
            raise AssertionError("Original or fallback play is nonphysical")
        if len(history) >= CUT[self.players]:
            return proposed
        return chosen_alternative(hand, target, history, proposed,
                                  self.players, self.mode)


def binomial_p(a, b):
    n = a + b
    return min(1., 2*sum(comb(n, j) for j in range(min(a,b)+1))/2**n) if n else 1.


def independent_first_divergence(cards, old, new, players):
    """Retrospectively validate first difference: champion already doomed.

    Only this audit sees original hands, never the live strategy.
    """
    for round_idx, (x, y) in enumerate(zip(old, new)):
        if x == y:
            continue
        assert x[0] == y[0]
        assert round_idx < CUT[players], ("changed after early cut", round_idx)
        previous = old[:round_idx]
        prior = [list(h) for h in cards]
        for _before, moves, _after in previous:
            for seat, rank in moves:
                prior[seat].remove(rank)
        changed = []
        old_actions, new_actions = dict(x[1]), dict(y[1])
        for seat, action in old_actions.items():
            if action == new_actions[seat]:
                continue
            hand = tuple(prior[seat])
            certificate = certified_doomed(
                hand, x[0], previous, action, active_count(players, previous))
            assert certificate is not None, (
                "H305 first divergence without fatal certificate",
                players, round_idx, seat, hand, action, new_actions[seat])
            assert new_actions[seat] in hand
            changed.append((seat, action, new_actions[seat], certificate))
        assert changed, "Nonidentical public trace without changed action"
        return round_idx+1, changed
    return None


def cohort(players, start, games=GAMES, audit=GAMES):
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("Only preregistered H305 cohorts")
    if not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("Invalid H305 size/audit")
    rules = {"champion":incumbent(players),
             "obsolete":H305EarlyCertifiedVeto(players, "obsolete"),
             "frontier":H305EarlyCertifiedVeto(players, "frontier")}
    total = {name:Counter() for name in rules}
    witnesses = {name:{} for name in MODES}
    paired = Counter()
    for k in range(games):
        seed = start + k
        cards = deal(players, Random(seed))
        assert tuple(map(len,cards)) == SIZES[players]
        assert Counter(v for hand in cards for v in hand) == Counter(
            {v:3 for v in range(1,11)})
        outcomes, traces = {}, {}
        for name, rule in rules.items():
            won, public = play(cards, rule, Random(seed+10000000),
                               trace=True, cards_per_turn=1)
            outcomes[name], traces[name] = won, public
            total[name]["games"] += 1
            total[name]["wins"] += int(won)
            if k < audit:
                assert (independent_replay(cards, public) > 10) == won
                for r, (_before, moves, _after) in enumerate(public):
                    assert tuple(s for s, _v in moves) == tuple(
                        s for s, n in enumerate(SIZES[players]) if n > r)
        for name in MODES:
            diff = independent_first_divergence(
                cards, traces["champion"], traces[name], players)
            if diff is not None:
                r, changed = diff
                assert not outcomes["champion"], (
                    "Fatal incumbent certificate contradicted original win",
                    players, seed, name, diff)
                total[name]["changed_games"] += 1
                total[name]["first_changes_round_"+str(r)] += 1
                total[name]["changed_actors_first_round"] += len(changed)
                witnesses[name].setdefault("first_divergence",
                    {"seed":seed,"round":r,"changes":changed})
            if outcomes[name] and not outcomes["champion"]:
                paired[name+"_rescues"] += 1
                witnesses[name].setdefault("first_rescue", seed)
            if outcomes["champion"] and not outcomes[name]:
                paired[name+"_regressions"] += 1
                raise AssertionError(("H305 proved nonregression violated",
                                      players,seed,name))
        if (k+1) % 50 == 0:
            print("H305_PROGRESS",players,start,k+1,flush=True)
    report = {"players":players,"start":start,"games":games,
        "counts":{n:dict(sorted(c.items())) for n,c in total.items()},
        "paired":dict(sorted(paired.items())),
        "exact_p":{mode:binomial_p(paired[mode+"_rescues"],
                                  paired[mode+"_regressions"]) for mode in MODES},
        "witnesses":witnesses,
        "one_card_original_attributed":True,
        "no_virgin_holdouts_or_champion_promotion":True}
    print("H305_COMPLETE "+json.dumps(report, sort_keys=True),flush=True)
    return report


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=STARTS)
    p.add_argument("start",type=int)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.players,a.start,a.games,a.audit)
