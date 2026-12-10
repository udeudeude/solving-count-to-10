"""H382: certifiably nonregressive rank-slot saturation at the EXISTING Bayesian cut.

LIVE policy uses only own hand and PUBLIC attributable plays, never opponents'
unplayed cards. Every override is provably fatal to the frozen champion's
chances if left unchanged. Original opening/prefix likelihood is preserved:
FOUR is touched only in legal final round 7; FIVE only from round 5; SIX
only from round 4. The penultimate planner has already run before an override.
Do NOT extend the overlay to earlier rounds without rebuilding the original
deal posterior for the modified opening.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard, pre_h395_four

ROUNDS = {4: 7, 5: 6, 6: 5}
CUT = {4: 6, 5: 4, 6: 3}
SEED_BASE = {4: 20402100000, 5: 20402200000, 6: 20402300000}
MODES = ("saturation", "doom", "both")
GAMES = 300


def public_spent(history):
    return Counter(rank for _t, moves, _u in history for _seat, rank in moves)


def monopolized_necessary(hand, target, history):
    """Ranks still needed for which THIS player owns ALL remaining copies.

    Three original copies per rank and public attribution provide a private
    monopoly certificate. Rank duplicates contribute only ONE required rank.
    """
    own = Counter(hand)
    shown = public_spent(history)
    if any(shown[v] > 3 for v in shown):
        raise ValueError("not an original three-copy public transcript")
    return tuple(sorted(v for v, c in own.items()
                        if target <= v <= 10 and c > 0
                        and c == 3 - shown[v]))


def saturated_forced(hand, target, history, players):
    """A private tight Hall/time-slot certificate, or None.

    If a seat monopolizes exactly m distinct necessary ranks with m legal
    full rows left, it MUST play the smallest of those ranks immediately.
    This necessity holds for EVERY possible configuration of other hands.
    """
    if players not in ROUNDS:
        raise ValueError("standard FOUR/FIVE/SIX only")
    m = ROUNDS[players] - len(history)
    if m < 1 or target > 10:
        return None
    necessary = monopolized_necessary(hand, target, history)
    return necessary[0] if len(necessary) == m else None


def fatal_last_copy(hand, target, history, normal, players):
    """Two logically sufficient proofs that normal cannot occur in a WIN."""
    if players not in ROUNDS or normal not in hand:
        raise ValueError("valid standard count and physical own action required")
    shown = public_spent(history)
    if normal < target or shown[normal] != 2:
        return None
    # At most one new rank per active player may be counted THIS row.
    if normal >= target + players:
        return "unreachable_last_copy"
    own = Counter(hand)
    # Lower still-needed value exclusively held by same seat cannot be
    # played concurrently with normal. Normal is the last surviving copy.
    for lower in range(target, normal):
        if own[lower] and own[lower] == 3 - shown[lower]:
            return "lower_private_monopoly"
    return None


def shield_decision(hand, target, history, normal, players, mode):
    """Return own-card replacement and independently checkable reason."""
    if mode not in MODES or normal not in hand:
        raise ValueError("unregistered mode/illegal normal action")
    if len(history) < CUT[players] or target > 10:
        return normal, None
    if mode in ("saturation", "both"):
        forced = saturated_forced(hand, target, history, players)
        if forced is not None and forced != normal:
            return forced, "tight_private_rank_slots"
    if mode in ("doom", "both"):
        why = fatal_last_copy(hand, target, history, normal, players)
        if why:
            options = sorted(set(hand) - {normal})
            if options:
                replacement = min(options, key=lambda v: (
                    v < target, abs(v - target), v))
                return replacement, why
    return normal, None


@dataclass(frozen=True)
class H382SafeOverlay:
    players: int
    mode: str
    reference: object

    def __post_init__(self):
        if self.players not in ROUNDS or self.mode not in MODES:
            raise ValueError("only frozen standard primary variants/modes")

    def __call__(self, hand, target, history, seat, rng):
        # On an already deviated FIVE/SIX path the final hand contains one
        # physical card, so no original-deal posterior is consulted anew.
        # FOUR changes only the last legal round, after its H262 planner.
        normal = self.reference(hand, target, history, seat, rng)
        action, _reason = shield_decision(
            hand, target, history, normal, self.players, self.mode)
        return action


def exact_p(rescues, regressions):
    n = rescues + regressions
    if n == 0:
        return 1.0
    return min(1., 2 * sum(comb(n, k) for k in
                          range(min(rescues, regressions) + 1)) / 2**n)


def compare(a, b):
    assert len(a) == len(b) and a
    r = sum(x and not y for x, y in zip(a, b))
    l = sum(y and not x for x, y in zip(a, b))
    n = len(a)
    delta = (r-l)/n
    var = (((r+l)/n - delta*delta)*n/(n-1)) if n>1 else 0.
    return dict(rescues=r, regressions=l, delta_pp=100*delta,
                approx_half95_pp=196*max(0.,var/n)**0.5,
                exact_p_two_sided=exact_p(r,l))


def first_divergence(h0, h1):
    for i in range(min(len(h0),len(h1))):
        if h0[i] != h1[i]:
            return i
    if len(h0) != len(h1):
        raise AssertionError("trace lengths differ with identical common rows")
    return None


def cohort(players, start, games=GAMES, audit=GAMES):
    if players not in ROUNDS or start not in (
        SEED_BASE[players], SEED_BASE[players]+10000
    ) or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("registered original-development cohort only")
    baseline = (pre_h395_four() if players==4 else champion_standard(players))
    arms = {"champion": baseline}
    arms.update({mode: H382SafeOverlay(players,mode,(pre_h395_four() if players==4 else champion_standard(players)))
                 for mode in MODES})
    flags = {name: bytearray(games) for name in arms}
    changed = Counter()
    reasons = Counter()
    witnesses = {}
    for i in range(games):
        seed = start+i
        original = deal(players, Random(seed))
        assert tuple(map(len,original)) == ((8,8,7,7) if players==4
                                           else (30//players,)*players)
        assert Counter(r for h in original for r in h) == Counter({
            r: 3 for r in range(1,11)})
        histories = {}
        for name,policy in arms.items():
            won,hist=play(original,policy,Random(seed+10000000),
                          cards_per_turn=1,trace=True)
            flags[name][i]=int(won)
            histories[name]=hist
            assert len(hist) <= ROUNDS[players]
            if not won:
                assert len(hist) == ROUNDS[players]
            for _t,moves,_a in hist:
                assert tuple(seat for seat,_v in moves)==tuple(range(players))
            if i<audit:
                assert (independent_replay(original,hist)>10)==won
        base_hist=histories["champion"]
        for name in MODES:
            guarded=histories[name]
            # A mathematical pointwise constraint, not a statistical hope.
            assert not (flags["champion"][i] and not flags[name][i]), (
                "PROVEN NONREGRESSION FAILURE", players,seed,name)
            div=first_divergence(base_hist,guarded)
            if div is not None:
                changed[name]+=1
                assert div >= CUT[players]
                assert not flags["champion"][i]
                old_actions=dict(base_hist[div][1])
                new_actions=dict(guarded[div][1])
                preceding=base_hist[:div]
                residual=[list(h) for h in original]
                for _t,moves,_a in preceding:
                    for seat,value in moves:
                        residual[seat].remove(value)
                for seat,normal in old_actions.items():
                    if normal == new_actions[seat]:
                        continue
                    target=base_hist[div][0]
                    replacement, reason = shield_decision(
                        tuple(residual[seat]),target,preceding,normal,players,name)
                    assert reason and replacement==new_actions[seat],(
                        "uncertified first divergence",players,seed,name,seat)
                    reasons[(name,reason)]+=1
                    witnesses.setdefault(name+"_first_"+reason,seed)
            if flags[name][i] and not flags["champion"][i]:
                witnesses.setdefault(name+"_rescue",seed)
        if (i+1)%100==0:
            print("H382_PROGRESS",players,start,i+1,flush=True)
    result=dict(experiment="H382",players=players,start=start,games=games,
        source_original_deck=True,independent_replays=(audit==games),
        champion={"wins":sum(flags["champion"]),
                  "flags_hex":bytes(flags["champion"]).hex()},
        policies={name:{"wins":sum(flags[name]),
                         "flags_hex":bytes(flags[name]).hex(),
                         "paired_vs_champion":compare(flags[name],
                                                     flags["champion"])}
                  for name in MODES},
        changed_traces=dict(changed),
        certified_first_changes={str(k):v for k,v in reasons.items()},
        first_witnesses=witnesses,
        statement="New legal development deals only; no new Bayesian opening, no virgin holdout, no THREE")
    print("H382_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=tuple(ROUNDS),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.players,a.start,a.games,a.audit)
