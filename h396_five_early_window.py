"""H396: playable FIVE earlier private Hall-window intervention with its own
original 30-card conditional Bayesian posterior. No hidden-hand access.

FIVE is the main large-group opportunity discovered in H391 (628 novel
window-only changes / 20,000 original champion prefixes). SIX has none.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb, factorial, prod
from random import Random
import argparse
import json

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from h186_count_certificate_standard import CountCertificateCharter
from h382_rank_slot_certificate_standard import monopolized_necessary
from h390_private_time_windows import private_certificate
from h216_five_portfolio import H216FivePortfolio
from game import deal, play
from final_round_reservation import independent_replay

MODE="count_rotate_certificate"
CAP=5000
STARTS=(20403400000,20403410000)
GAMES=300


@dataclass(frozen=True)
class H396Opening:
    """Before fourth reveal use H216 historical early charter plus forced ranks."""
    def __call__(self,hand,target,history,seat,rng):
        old=CountCertificateCharter(5,MODE)(
            hand,target,history,seat,rng)
        if len(history)==3 and target<=10:
            cert=private_certificate(target,
                monopolized_necessary(hand,target,history),5,3)
            if cert["status"]=="forced":
                action=cert["forced_now"]
                assert action in hand
                return action
        return old


@lru_cache(maxsize=128)
def h396_plan(public):
    """Exact physical posterior under altered H396 prior actions.

    Full public four-round attributable trace only; residual hands are five
    unknown PAIRS. Enumerate only hypothetical worlds conditional on H396's
    own opening convention, not actual opponents' private hands.
    """
    public=tuple(public)
    if len(public)!=4 or any(tuple(s for s,_v in moves)!=(0,1,2,3,4)
                             for _t,moves,_a in public):
        raise ValueError("four attributable FIVE rounds required")
    used=Counter(v for _t,moves,_a in public for _s,v in moves)
    remaining=tuple(3-used[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=10:
        raise ValueError("invalid original physical residual")
    target=public[-1][2]
    if target>10 or any(remaining[v-1]==0 for v in range(target,11)):
        return (), (0,0,0,"rank_dead_or_already_done")
    pool=[v for v in range(1,11) for _ in range(remaining[v-1])]
    pairs=candidate_pairs(pool)
    opened=H396Opening()
    prior=[Counter(v for _t,moves,_a in public for p,v in moves
                   if p==seat) for seat in range(5)]
    options=[]
    divisors=[]
    for seat in range(5):
        compatible=[]
        ds=[]
        for pair in pairs:
            if prior_play_compatible(opened,pair,public,seat):
                compatible.append(pair)
                ds.append(prod(factorial(prior[seat][v]+pair.count(v))
                               for v in range(1,11)))
        if not compatible:
            raise AssertionError(("H396 empty true-prior seat support",seat,public))
        options.append(tuple(compatible))
        divisors.append(tuple(ds))
    @lru_cache(maxsize=None)
    def count_worlds(seat,left):
        if seat==5:
            return int(not any(left))
        total=0
        for a,b in options[seat]:
            if left[a-1]<(2 if a==b else 1) or left[b-1]<1:
                continue
            next_left=list(left)
            next_left[a-1]-=1
            next_left[b-1]-=1
            total+=count_worlds(seat+1,tuple(next_left))
        return total
    nworlds=count_worlds(0,remaining)
    if nworlds==0:
        raise AssertionError("H396 actual public incompatible with all original decks")
    if nworlds>CAP:
        return (), (nworlds,0,0,"computational_fallback")

    worlds=[]
    picked=[0]*5
    denominator_unit=6**10
    def enumerate_worlds(seat,left,denom):
        if seat==5:
            if any(left):
                raise AssertionError("unallocated original cards")
            if denominator_unit%denom:
                raise AssertionError("physical multiplicity nonintegral")
            ix=tuple(picked)
            hands=tuple(options[s][ix[s]] for s in range(5))
            outcomes=0
            for mask in range(32):
                chosen=tuple(hands[s][(mask>>(4-s))&1] for s in range(5))
                counts=Counter(chosen)
                if win_from_fourth(target,
                      tuple(counts.get(v,0) for v in range(1,11)),remaining):
                    outcomes|=1<<mask
            worlds.append((ix,denominator_unit//denom,outcomes))
            return
        for j,(a,b) in enumerate(options[seat]):
            if left[a-1]<(2 if a==b else 1) or left[b-1]<1:
                continue
            next_left=list(left)
            next_left[a-1]-=1
            next_left[b-1]-=1
            picked[seat]=j
            enumerate_worlds(seat+1,tuple(next_left),
                             denom*divisors[seat][j])
    enumerate_worlds(0,remaining,1)
    if len(worlds)!=nworlds:
        raise AssertionError("posterior world enumeration mismatch")
    mass=sum(w for _idx,w,_outcome in worlds)
    assert mass>0
    def score(tables):
        return sum(w*bool(outcome&(1<<sum(tables[s][ix[s]]<<(4-s)
                          for s in range(5))))
                   for ix,w,outcome in worlds)
    def improve(tables,order):
        for _round in range(3):
            flips=0
            for seat in order:
                gains=[0]*len(options[seat])
                toggle=1<<(4-seat)
                for ix,w,outcome in worlds:
                    hand=options[seat][ix[seat]]
                    if hand[0]==hand[1]:
                        continue
                    mask=sum(tables[s][ix[s]]<<(4-s) for s in range(5))
                    gains[ix[seat]]+=w*(int(bool(outcome&(1<<(mask^toggle))))-
                                        int(bool(outcome&(1<<mask))))
                for j,g in enumerate(gains):
                    if g>0:
                        tables[seat][j]^=1
                        flips+=1
            if not flips:
                break
        return tables
    def start(kind):
        result=[]
        for seat,hands in enumerate(options):
            row=[]
            for hand in hands:
                a,b=hand
                if kind=="low": choice=0
                elif kind=="high": choice=1
                elif kind=="alternate": choice=int(seat%2==0)
                elif kind=="anti_alternate": choice=int(seat%2==1)
                elif kind=="target": choice=int(b==target and a!=target)
                elif kind=="progress": choice=int(abs(b-target)<abs(a-target))
                else: raise ValueError("unknown start")
                row.append(choice)
            result.append(row)
        return result
    best=start("low")
    best_score=score(best)
    for name in ("low","high","alternate","anti_alternate","target","progress"):
        for order in (range(5),range(4,-1,-1)):
            candidate=improve(start(name),order)
            value=score(candidate)
            if value>best_score:
                best,best_score=candidate,value
    assert 0<=best_score<=mass
    return (tuple({hand:hand[best[s][j]]
                   for j,hand in enumerate(options[s])}
                  for s in range(5)),
            (nworlds,mass,best_score,"exact_original_posterior"))


@dataclass(frozen=True)
class H396Five:
    terminal: str="bayes"

    def __post_init__(self):
        if self.terminal not in ("bayes","min"):
            raise ValueError("only two frozen terminal modes")

    def __call__(self,hand,target,history,seat,rng):
        if len(history)<4:
            return H396Opening()(hand,target,history,seat,rng)
        if self.terminal=="min":
            return min(hand)
        if len(hand)!=2 or len(history)!=4:
            return min(hand)
        tables,info=h396_plan(tuple(history))
        if not tables:
            return min(hand)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("real own hand missing from coherent posterior",
                                  seat,own,info))
        choice=tables[seat][own]
        assert choice in hand
        return choice


def paired(candidate,baseline):
    if len(candidate)!=len(baseline) or len(candidate)<2:
        raise ValueError("matched binary flags required")
    r=sum(x and not y for x,y in zip(candidate,baseline))
    g=sum(y and not x for x,y in zip(candidate,baseline))
    n=len(candidate)
    m=r+g
    p=min(1.,2*sum(comb(m,j) for j in range(min(r,g)+1))/2**m) if m else 1.
    diff=(r-g)/n
    var=((r+g)/n-diff**2)*n/(n-1)
    return dict(rescues=r,regressions=g,delta_pp=100*diff,
                approx_half95_pp=196*(max(0,var)/n)**.5,
                exact_p_two_sided=p)


def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("frozen FIVE development start/games/audit required")
    arms={"H216":H216FivePortfolio(),
          "H396_bayes":H396Five("bayes"),
          "H396_weak":H396Five("min")}
    flags={k:bytearray(games) for k in arms}
    changed=Counter()
    first={}
    for k in range(games):
        seed=start+k
        physical=deal(5,Random(seed))
        assert tuple(map(len,physical))==(6,)*5
        assert Counter(v for hand in physical for v in hand)==Counter({
            v:3 for v in range(1,11)})
        traces={}
        for name,policy in arms.items():
            won,history=play(physical,policy,Random(seed+10000000),
                             cards_per_turn=1,trace=True)
            flags[name][k]=int(won)
            traces[name]=history
            assert len(history)<=6
            if not won: assert len(history)==6
            assert all(tuple(s for s,_v in moves)==(0,1,2,3,4)
                       for _t,moves,_a in history)
            if k<audit:
                assert (independent_replay(physical,history)>10)==won
        old=traces["H216"]
        new=traces["H396_bayes"]
        assert old[:min(len(old),3)]==new[:min(len(new),3)]
        assert new[:min(len(new),4)]==traces["H396_weak"][:min(len(new),4)]
        different=old[:4]!=new[:4]
        changed["earlier_four_changed_deals"]+=int(different)
        if different:
            assert not flags["H216"][k], ("forced override changed old victory",seed)
            first.setdefault("first_window_change",seed)
        if len(new)>=4 and new[3][2]<=10:
            # On the true original deck, the real private pairs MUST occur
            # in the reconditioned original-deal support (unless capped).
            tables,info=h396_plan(new[:4])
            if tables:
                residual=[list(h) for h in physical]
                for _t,moves,_a in new[:4]:
                    for s,v in moves: residual[s].remove(v)
                for s in range(5):
                    assert tuple(sorted(residual[s])) in tables[s]
                changed["exact_posterior_supported_deals"]+=1
            else:
                changed["posterior_fallback_deals"]+=1
                if info[-1]=="computational_fallback":
                    changed["computational_fallback_deals"]+=1
        for name in ("H396_bayes","H396_weak"):
            if flags[name][k] and not flags["H216"][k]:
                first.setdefault(name+"_first_rescue",seed)
            if flags["H216"][k] and not flags[name][k]:
                first.setdefault(name+"_first_regression",seed)
        if (k+1)%50==0:
            print("H396_PROGRESS",start,k+1,flush=True)
    out=dict(experiment="H396",players=5,start=start,games=games,
             original_decks_and_six_full_rows_verified=True,
             independent_full_game_physical_replay=(audit==games),
             baseline={"wins":sum(flags["H216"]),
                       "flags_hex":bytes(flags["H216"]).hex()},
             candidates={name:{"wins":sum(flags[name]),
                 "flags_hex":bytes(flags[name]).hex(),
                 "paired_vs_H216":paired(flags[name],flags["H216"])}
                 for name in ("H396_bayes","H396_weak")},
             mechanisms=dict(changed),first_witnesses=first,
             caveat="FIVE-only exploratory development, not a holdout or qualified promotion; exact conditional original posterior when uncapped, legal stated fallback when capped")
    print("H396_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games,a.audit)
