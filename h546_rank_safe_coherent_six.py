"""H546: coherent SIX risk-safe H543 first-row chart, original-deal posterior.

Pre-frozen full-game test on two 300-game development blocks. The only
policy access during live play is (own hand, target, PUBLIC attributable
history, seat, RNG). The hypothetical fourth-row physical-deal posterior
is conditioned on H546's own first-three-round policy, not H196's.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal, play
from h543_four_rank_mask_trial import role_pick
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay

STARTS = (20412160000, 20412161000)
GAMES = 300
MODES = ("H196", "H546_weak", "H546")
CAP = 10000

@dataclass(frozen=True)
class H546Opening:
    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0 <= seat < 6:
            raise ValueError("six own-hand and seat required")
        if not history:
            if target != 1 or len(hand) != 5:
                raise AssertionError("H546 original opening requires target 1 and five cards")
            return role_pick(hand, seat, 6, 7)
        if len(history) < 3:
            return pre_h191_standard(6)(hand, target, history, seat, rng)
        return pre_h126_six()(hand, target, history, seat, rng)

@lru_cache(maxsize=192)
def h546_plan(public):
    if len(public) != 3:
        raise ValueError("requires exactly three publicly attributable rows")
    return exact_public_team_plan_six(
        tuple(public), CAP, 2, "best", "h546_risk_safe", "initial", "portfolio")

@dataclass(frozen=True)
class H546CoherentSix:
    def __call__(self, hand, target, history, seat, rng):
        opening = H546Opening()
        if len(history) != 3 or len(hand) != 2:
            return opening(hand, target, history, seat, rng)
        tables, mass, info = h546_plan(tuple(history))
        if not tables:
            return opening(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H546 conditioned public posterior omits true private pair",
                                  seat, own, info))
        if not 0 <= info[1] <= info[2] <= mass:
            raise AssertionError("H546 posterior objective monotonicity violated")
        card = tables[seat][own]
        if card not in hand:
            raise AssertionError("H546 conditional planner attempted absent card")
        return card

def exact_p(rescues, regressions):
    n = rescues + regressions
    if n == 0:
        return 1.
    # stable exact two-sided discordant-pair binomial probability
    return min(1., 2 * sum(comb(n, k) for k in range(min(rescues, regressions)+1))/2**n)

def first_score(hist):
    counts = Counter(v for _seat, v in hist[0][1])
    t = hist[0][2]
    return {"through3": int(t>=4), "through4": int(t>=5),
            "first_row_fatal": int(any(counts[v]==3 for v in range(t, 11)))}

def trial(start, games=GAMES, audit=GAMES):
    if start not in STARTS or not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("H546 frozen two 300-game development cohorts only")
    flags = {mode: bytearray(games) for mode in MODES}
    stats, examples = Counter(), {}
    for i in range(games):
        seed = start + i
        original = deal(6, Random(seed))
        assert tuple(map(len, original)) == (5,)*6
        assert Counter(v for h in original for v in h)==Counter({v:3 for v in range(1,11)})
        policies = {"H196": champion_standard(6),
                    "H546_weak": H546Opening(),
                    "H546": H546CoherentSix()}
        history_by_mode = {}
        for mode in MODES:
            won, history = play(original, policies[mode], Random(seed+10000000),
                                cards_per_turn=1, trace=True)
            assert won or len(history) == 5
            assert len(history) <= 5
            assert all(tuple(seat for seat,_ in row)==tuple(range(6))
                       for _before,row,_after in history)
            if i < audit:
                assert (independent_replay(original,history)>10)==won
            flags[mode][i] = int(won)
            history_by_mode[mode] = history
            for metric, val in first_score(history).items():
                stats[mode+"_"+metric] += val
        assert history_by_mode["H546"][:3] == history_by_mode["H546_weak"][:3]
        for base in ("H196", "H546_weak"):
            if flags["H546"][i] and not flags[base][i]:
                examples.setdefault("rescue_vs_"+base, seed)
            if flags[base][i] and not flags["H546"][i]:
                examples.setdefault("regression_vs_"+base, seed)
        if len(history_by_mode["H546"]) > 3:
            public=tuple(history_by_mode["H546"][:3])
            tables,mass,info=h546_plan(public)
            stats["eligible_posterior"]+=int(bool(tables))
            stats["skipped_large_posterior"]+=int(not tables and info[0]>CAP)
            stats["strict_posterior_gain"]+=int(bool(tables) and info[2]>info[1])
            if tables and i<audit:
                leftovers=[list(h) for h in original]
                for _target,row,_after in public:
                    for seat,card in row:
                        leftovers[seat].remove(card)
                for seat, hand in enumerate(leftovers):
                    own=tuple(sorted(hand))
                    assert len(own)==2
                    assert prior_play_compatible(H546Opening(),own,public,seat)
                    assert own in tables[seat], ("missing support",seed,seat,own)
                    assert dict(history_by_mode["H546"][3][1])[seat]==tables[seat][own]
        if (i+1)%50==0:
            print("H546_PROGRESS",start,i+1,
                  {k:sum(v) for k,v in flags.items()},flush=True)
    paired={}
    for base in ("H196","H546_weak"):
        rescues=sum(int(a and not b) for a,b in zip(flags["H546"],flags[base]))
        regressions=sum(int(b and not a) for a,b in zip(flags["H546"],flags[base]))
        paired[base]={"rescues":rescues,"regressions":regressions,
                      "exact_two_sided_p":exact_p(rescues,regressions)}
    result={"experiment":"H546","players":6,"start":start,"games":games,
            "wins":{m:sum(v) for m,v in flags.items()},
            "paired":paired,"stats":dict(stats),"examples":examples,
            "flags_hex":{m:bytes(v).hex() for m,v in flags.items()},
            "original_physical_decks":True,"one_card_standard":True,
            "full_game":True,"all_original_games_independently_replayed":audit==games,
            "no_virgin_championship_holdouts_used":True}
    print("H546_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=300)
    p.add_argument("--audit",type=int,default=300)
    a=p.parse_args()
    trial(a.start,a.games,a.audit)
