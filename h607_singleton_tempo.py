"""H607: legal public-unique singleton target tempo, original FOUR/FIVE/SIX.

The acting policy sees ONLY own hand, public attributable history, seat and
the supplied random generator. A separate offline auditor uses complete deals.
The FOUR terminal plan is rebuilt under H607's ACTUAL alternative opening,
rather than incorrectly applying an H384 likelihood to an altered history.
"""
import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible, subtract, weight_of_world, winner
from h384_early_slot_coherent_four import H384Opening
from h382_rank_slot_certificate_standard import saturated_forced
from standard_champions import champion_standard

CAP = {4: 7, 5: 6, 6: 5}
STARTS = {4: (20607040000, 20607040100),
          5: (20607050000, 20607050100),
          6: (20607060000, 20607060100)}
GAMES = 60


def tempo_choice(players, mode, hand, target, history, seat, proposed):
    """Preagreed change using NO other hand or invisible information."""
    if mode not in ("spend", "reserve"):
        raise ValueError("H607 tempo mode must be spend or reserve")
    if len(history) != CAP[players]-2 or not 1 <= target <= 10:
        return proposed
    if len(set(hand)) < 2 or target not in hand:
        return proposed
    # All prior cards are PUBLIC with attributed seats.
    public_used = Counter(v for _, row, _ in history for _, v in row)
    if public_used[target] != 2:
        return proposed
    if players == 4:
        if seat < 2 or saturated_forced(hand, target, history, 4) is not None:
            return proposed
    if mode == "spend":
        return target
    if proposed != target:
        return proposed
    others = sorted(set(hand)-{target})
    obsolete = [x for x in others if x < target]
    return obsolete[-1] if obsolete else others[-1]


@dataclass(frozen=True)
class H607FourOpening:
    mode: str

    def __call__(self, hand, target, history, seat, rng):
        proposed = H384Opening()(hand, target, history, seat, rng)
        return tempo_choice(4, self.mode, hand, target, history, seat,
                            proposed)


@lru_cache(maxsize=128)
def h607_four_plan(public, mode):
    """Exact original 8/8/7/7 Bayesian final table, H607-policy-conditioned.

    All possible ORIGINAL physical worlds are hypothetical, not live hands.
    The compatibility test uses H607FourOpening for every historical action.
    """
    public = tuple(public)
    if mode not in ("spend", "reserve") or len(public) != 6:
        raise ValueError("six FOUR public rounds and a registered mode required")
    if any(tuple(s for s, _ in row) != (0,1,2,3)
           for _before,row,_after in public):
        raise AssertionError("public seat attribution invalid")
    used = Counter(v for _,row,_ in public for _,v in row)
    remaining = tuple(3-used[v] for v in range(1,11))
    if min(remaining) < 0 or sum(remaining) != 6:
        raise AssertionError("not original FOUR physical residual")
    pairs = tuple(h for h in combinations_with_replacement(range(1,11),2)
                  if subtract(remaining,h) is not None)
    singles = tuple((r,) for r in range(1,11) if remaining[r-1])
    opening = H607FourOpening(mode)
    supports = tuple(tuple(h for h in (pairs if s < 2 else singles)
                           if compatible(public,s,h,opening))
                     for s in range(4))
    if any(not h for h in supports):
        raise AssertionError("empty H607 FOUR posterior support")
    worlds = []
    for a in supports[0]:
        rem_a = subtract(remaining,a)
        for b in supports[1]:
            rem_b = subtract(rem_a,b)
            if rem_b is None:
                continue
            for c in supports[2]:
                rem_c = subtract(rem_b,c)
                if rem_c is None:
                    continue
                for d in supports[3]:
                    rem_d = subtract(rem_c,d)
                    if rem_d is None or any(rem_d):
                        continue
                    hands = (a,b,c,d)
                    wt = weight_of_world(public,hands,remaining,"initial")
                    if wt <= 0:
                        raise AssertionError("nonpositive original deal likelihood")
                    payoff = tuple(winner(public[-1][2], *hands, x, y)
                                   for x in a for y in b)
                    if len(payoff) != 4:
                        raise AssertionError("FOUR must retain two long-hand choices")
                    worlds.append((a,b,wt,payoff))
    if not worlds:
        raise AssertionError("zero compatible original H607 FOUR worlds")
    kinds = {seat: sorted({w[seat] for w in worlds}) for seat in (0,1)}
    grouped = {seat:defaultdict(list) for seat in (0,1)}
    for w in worlds:
        for seat in (0,1):
            grouped[seat][w[seat]].append(w)
    def fresh(bits):
        return {seat:{hand:bits[seat] for hand in kinds[seat]}
                for seat in (0,1)}
    def value(policy):
        return sum(wt*pay[2*policy[0][a]+policy[1][b]]
                   for a,b,wt,pay in worlds)
    def improve(policy,order):
        for _ in range(4):
            changed = 0
            for seat in order:
                for hand in kinds[seat]:
                    if hand[0] == hand[1]:
                        continue
                    score = [0,0]
                    for a,b,wt,pay in grouped[seat][hand]:
                        other = policy[1-seat][b if seat == 0 else a]
                        for act in (0,1):
                            k = 2*act+other if seat == 0 else 2*other+act
                            score[act] += wt*pay[k]
                    if score[0] != score[1]:
                        new = int(score[1] > score[0])
                        changed += (new != policy[seat][hand])
                        policy[seat][hand] = new
            if not changed:
                break
        return policy
    best, best_score = None, -1
    for bits in ((0,0),(1,1),(0,1),(1,0)):
        for order in ((0,1),(1,0)):
            table = improve(fresh(bits),order)
            score = value(table)
            if score > best_score:
                best, best_score = table, score
    mass = sum(w[2] for w in worlds)
    assert 0 <= best_score <= mass
    return ({s:{hand:hand[bit] for hand,bit in best[s].items()}
             for s in (0,1)}, (len(worlds),mass,best_score))


@dataclass
class H607SingletonTempo:
    players: int
    mode: str
    base: object = field(init=False, repr=False)

    def __post_init__(self):
        if self.players not in CAP or self.mode not in ("spend","reserve"):
            raise ValueError("FOUR/FIVE/SIX and registered tempo mode required")
        self.base = champion_standard(self.players) if self.players != 4 else None

    def __call__(self, hand, target, history, seat, rng):
        if self.players == 4:
            if len(history) < 6:
                return H607FourOpening(self.mode)(
                    hand,target,history,seat,rng)
            if len(hand) == 1:
                return hand[0]
            if seat not in (0,1) or len(hand) != 2:
                raise AssertionError("invalid FOUR final hand")
            tables,stats = h607_four_plan(tuple(history),self.mode)
            own = tuple(sorted(hand))
            if own not in tables[seat]:
                raise AssertionError(("H607 posterior lost actual private type",
                                      seat,own))
            return tables[seat][own]
        proposed = self.base(hand,target,history,seat,rng)
        return tempo_choice(self.players,self.mode,hand,target,history,
                            seat,proposed)


def paired(new, old):
    if len(new) != len(old) or len(old) < 2:
        raise ValueError("paired independent original games required")
    rescues = sum(a and not b for a,b in zip(new,old))
    regressions = sum(b and not a for a,b in zip(new,old))
    n = rescues+regressions
    p = min(1.0, 2*sum(comb(n,k) for k in range(min(rescues,regressions)+1))
            /2**n) if n else 1.0
    return dict(rescues=rescues,regressions=regressions,
                delta_pp=100*(rescues-regressions)/len(new),
                exact_p_two_sided=p)


def cohort(players,start,games=GAMES):
    if players not in STARTS or start not in STARTS[players] or not 2<=games<=GAMES:
        raise ValueError("only preregistered FOUR/FIVE/SIX development cohorts")
    flags = {name:bytearray(games) for name in ("champion","spend","reserve")}
    interactions = Counter()
    witnesses = {}
    for k in range(games):
        seed = start+k
        original = deal(players,Random(seed))
        expected = (8,8,7,7) if players == 4 else (30//players,)*players
        assert tuple(map(len,original)) == expected
        assert Counter(v for hand in original for v in hand) == Counter(
            {r:3 for r in range(1,11)})
        traces = {}
        for name in flags:
            policy = (champion_standard(players) if name == "champion"
                      else H607SingletonTempo(players,name))
            won,trace = play(original,policy,Random(seed+10_000_000),
                             trace=True,cards_per_turn=1)
            assert (independent_replay(original,trace)>10) == won
            assert len(trace)<=CAP[players] and (won or len(trace)==CAP[players])
            assert all(tuple(s for s,_v in moves)==tuple(range(players))
                       for _,moves,_ in trace)
            traces[name]=trace
            flags[name][k]=int(won)
        for name in ("spend","reserve"):
            a,b=traces["champion"],traces[name]
            # All earlier rounds are EXACTLY those of the incumbent.
            assert a[:CAP[players]-2]==b[:CAP[players]-2],(players,seed,name)
            changed = (len(a)>CAP[players]-2 and len(b)>CAP[players]-2
                       and a[CAP[players]-2][1]!=b[CAP[players]-2][1])
            interactions[name+"_penultimate_changed"] += int(changed)
            interactions[name+"_transcript_changed"] += int(a!=b)
            if flags[name][k] and not flags["champion"][k]:
                witnesses.setdefault(name+"_rescue",seed)
            if flags["champion"][k] and not flags[name][k]:
                witnesses.setdefault(name+"_regression",seed)
        if (k+1)%20==0:
            print("H607_PROGRESS",players,start,k+1,flush=True)
    report = dict(experiment="H607",players=players,start=start,
                  games=games,source_engine="game.deal/play",
                  independent_physical_replay=True,
                  reference="H384" if players==4 else "H398" if players==5 else "H196",
                  wins={name:sum(flag) for name,flag in flags.items()},
                  flags_hex={name:bytes(flag).hex() for name,flag in flags.items()},
                  compared={name:paired(flags[name],flags["champion"])
                            for name in ("spend","reserve")},
                  interactions=dict(interactions),first_witnesses=witnesses,
                  interpretation="Prospective legal original-deal development only; no championship holdouts or promotion.")
    print("H607_COMPLETE "+json.dumps(report,sort_keys=True),flush=True)
    return report


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=GAMES)
    args=parser.parse_args()
    cohort(args.players,args.start,args.games)
