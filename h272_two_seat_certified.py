"""H272: two-seat certified target ownership, FIVE/SIX STANDARD.

The one-card opening uses ONLY own hand and attributed public history. At
the third-last round, exactly one target-rank copy must already be public;
two surviving copies create potential simultaneous extinction. Two publicly selected seats may spend the target, accepting a premeasured
collision risk; an outsider holding both remaining targets may safely claim. A distinct likelihood, conditioned on the ENTIRE altered opening,
is used at the final-two-round Bayesian cut. No true opponents' hands.
FOUR remains H262 and is checked in skeptical tests; never replaced.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import factorial, prod
from random import Random
import argparse
import json

from game import play, deal
from final_round_reservation import independent_replay
from h186_count_certificate_standard import CountCertificateCharter
from h216_five_portfolio import H216FivePortfolio
from h196_bidirectional_six import H196BidirectionalSix
from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from exact_public_team_six import exact_public_team_plan_six
from h256_terminal_ten_public_lottery import paired_exact_p

CUT = {5:3, 6:2}
SIZES = {5:(6,)*5, 6:(5,)*6}
MODES = ("dual_certified",)
SEEDS = {5:(1921500000,1922500000),6:(1921600000,1922600000)}
GAMES = 400

def trigger(players, target, history):
    """Only public evidence, never a private distribution test."""
    return (players in CUT and len(history)==CUT[players]
            and 2 <= target <= 10
            and sum(v==target for _,moves,_ in history for _,v in moves)==1)

def prior_trigger(players, history):
    """Whether the altered third-last opening was publicly due."""
    cut=CUT[players]
    return len(history)>cut and trigger(players,history[cut][0],history[:cut])

def privileged(players, target, history, mode):
    """Choose two nominated seats from attributable public cards, not hands."""
    if mode != "dual_certified":
        raise ValueError("H272 only supports the frozen two-seat protocol")
    if players == 5:
        first = (target + len(history)) % players
        second = (first + 1) % players
    elif players == 6:
        from h266_public_nominator_census import public_nominees
        first = public_nominees(6, target, history)["least_future_exposed"]
        second = (target + len(history)) % players
        if first == second:
            second = (first + 1) % players
    else:
        raise ValueError("H272 supports FIVE/SIX only")
    assert first != second
    return (first, second)


def mutex_action(hand, intended, seat, owners, target):
    """Two target owners claim; outsiders use only safe double monopoly."""
    if intended not in hand:
        raise AssertionError("nonphysical source action")
    if seat in owners and target in hand:
        return target
    if seat not in owners and hand.count(target) == 2:
        return target
    if seat not in owners and intended == target:
        alternatives = [v for v in hand if v != target]
        if alternatives:
            return min(alternatives)
    return intended


@dataclass(frozen=True)
class H272Opening:
    players: int
    mode: str
    def __post_init__(self):
        if self.players not in CUT or self.mode not in MODES:
            raise ValueError("frozen FIVE/SIX opening and owner modes only")
    def __call__(self,hand,target,history,seat,rng):
        if self.players==5:
            base=CountCertificateCharter(5,"count_rotate_certificate")
        else:
            from standard_champions import pre_h191_standard
            base=pre_h191_standard(6)
        intended=base(hand,target,history,seat,rng)
        if not trigger(self.players,target,history):
            return intended
        owner=privileged(self.players,target,history,self.mode)
        return mutex_action(hand,intended,seat,owner,target)


@lru_cache(maxsize=64)
def h272_five_plan(public,mode):
    """Exact *original-deal weighted*, changed-opening FIVE Bayesian tables.

    Reimplements the H216 final optimizer using compatibility with H272,
    NOT H216/H188's incompatible old opening. The predeclared cap preserves
    computability and the public fallback to the original charter.
    """
    if mode not in MODES or len(public)!=4 or not prior_trigger(5,public):
        raise ValueError("four-round H272 public trigger required")
    target=public[-1][2]
    shown=Counter(v for _,moves,_ in public for _,v in moves)
    remain=tuple(3-shown[v] for v in range(1,11))
    if min(remain)<0 or sum(remain)!=10:
        raise ValueError("invalid original physical FIVE deck")
    if target>10 or any(remain[v-1]==0 for v in range(target,11)):
        return (),0,(0,0,0,0)
    pool=[v for v in range(1,11) for _ in range(remain[v-1])]
    pairs=candidate_pairs(pool)
    reference=H272Opening(5,mode)
    base=CountCertificateCharter(5,"count_rotate_certificate")
    prior=[Counter(v for _,moves,_ in public for p,v in moves if p==seat)
           for seat in range(5)]
    options=[]
    denom=[]
    for seat in range(5):
        local=[]
        div=[]
        for pair in pairs:
            if not prior_play_compatible(reference,pair,public,seat):
                continue
            action=base(pair,target,public,seat,Random(0))
            if action not in pair:
                raise AssertionError("H272 baseline action missing")
            local.append((pair,pair.index(action)))
            div.append(prod(factorial(prior[seat][v]+pair.count(v))
                            for v in range(1,11)))
        if not local:
            raise AssertionError(("H272 true-deal public support empty",seat))
        options.append(tuple(local))
        denom.append(tuple(div))
    @lru_cache(maxsize=None)
    def world_count(seat,left):
        if seat==5:return int(not any(left))
        n=0
        for pair,_ in options[seat]:
            a,b=pair[0]-1,pair[1]-1
            if left[a] < (2 if a==b else 1) or left[b]<1:continue
            nxt=list(left)
            nxt[a]-=1;nxt[b]-=1
            n+=world_count(seat+1,tuple(nxt))
        return n
    nw=world_count(0,remain)
    if nw==0:
        raise AssertionError("H272 no globally compatible original deal")
    if nw>5000:
        return (),0,(nw,0,0,0)
    indexed=[]
    chosen=[0]*5
    def visit(seat,left,denominator):
        if seat==5:
            if any(left):raise AssertionError("unconsumed physical cards")
            numerator=6**10
            if numerator%denominator:raise AssertionError("nonintegral original weight")
            indexed.append((tuple(chosen),numerator//denominator))
            return
        for ix,(pair,_) in enumerate(options[seat]):
            a,b=pair[0]-1,pair[1]-1
            if left[a] < (2 if a==b else 1) or left[b]<1:continue
            nxt=list(left)
            nxt[a]-=1;nxt[b]-=1
            chosen[seat]=ix
            visit(seat+1,tuple(nxt),denominator*denom[seat][ix])
    visit(0,remain,1)
    if len(indexed)!=nw:raise AssertionError("H272 enumeration mismatch")
    @lru_cache(maxsize=50000)
    def winner(actions):
        counts=[0]*10
        for a in actions:counts[a-1]+=1
        return int(win_from_fourth(target,tuple(counts),remain))
    initial=[[pick for _pair,pick in row] for row in options]
    def actions(ix,tables):
        return tuple(options[s][ix[s]][0][tables[s][ix[s]]] for s in range(5))
    def score(tables):
        return sum(wt*winner(actions(ix,tables)) for ix,wt in indexed)
    def improve(tables,order):
        for _ in range(4):
            flips=0
            for seat in order:
                gain=[0]*len(options[seat])
                for ix,wt in indexed:
                    local=ix[seat]
                    pair=options[seat][local][0]
                    if pair[0]==pair[1]:continue
                    joint=list(actions(ix,tables))
                    old=winner(tuple(joint))
                    joint[seat]=pair[1-tables[seat][local]]
                    gain[local]+=wt*(winner(tuple(joint))-old)
                for i,g in enumerate(gain):
                    if g>0:
                        tables[seat][i]=1-tables[seat][i]
                        flips+=1
            if not flips:break
        return tables
    def start(label):
        if label=="base":return [row[:] for row in initial]
        if label=="low":return [[0]*len(row) for row in options]
        if label=="high":return [[1]*len(row) for row in options]
        if label=="inverse":return [[1-x for x in row] for row in initial]
        if label=="even":return [[int(s%2==0)]*len(row) for s,row in enumerate(options)]
        return [[int(s%2==1)]*len(row) for s,row in enumerate(options)]
    best_tables=start("base")
    old=best=score(best_tables)
    for label in ("base","low","high","inverse","even","odd"):
        for order in (tuple(range(5)),tuple(range(4,-1,-1))):
            table=improve(start(label),order)
            val=score(table)
            if val>best:
                best=val
                best_tables=table
    mass=sum(wt for _,wt in indexed)
    if not 0<=old<=best<=mass:raise AssertionError("H272 expected score invalid")
    result=tuple({pair:pair[best_tables[s][i]]
                  for i,(pair,_pick) in enumerate(options[s])}
                 for s in range(5))
    return result,mass,(nw,old,best,mass)


@dataclass(frozen=True)
class H272Coherent:
    players: int
    mode: str="dual_certified"
    def __post_init__(self):
        if self.players not in CUT or self.mode not in MODES:
            raise ValueError("unsupported H272 participant/mode")
    def __call__(self,hand,target,history,seat,rng):
        cut=CUT[self.players]
        if len(history)<=cut:
            return H272Opening(self.players,self.mode)(
                hand,target,history,seat,rng)
        if not prior_trigger(self.players,history):
            return (H216FivePortfolio() if self.players==5 else H196BidirectionalSix())(
                hand,target,history,seat,rng)
        if self.players==5 and len(history)==4 and len(hand)==2:
            tables,_mass,_diag=h272_five_plan(tuple(history),self.mode)
            if tables:
                own=tuple(sorted(hand))
                if own not in tables[seat]:
                    raise AssertionError(("H272 FIVE own cards excluded",seat,own))
                return tables[seat][own]
            return CountCertificateCharter(5,"count_rotate_certificate")(
                hand,target,history,seat,rng)
        if self.players==6 and len(history)==3 and len(hand)==2:
            tables,_mass,_diag=exact_public_team_plan_six(
                tuple(history),10000,2,"best",
                "h272_"+self.mode,"initial","portfolio")
            if tables:
                own=tuple(sorted(hand))
                if own not in tables[seat]:
                    raise AssertionError(("H272 SIX own cards excluded",seat,own))
                return tables[seat][own]
            from standard_champions import pre_h126_six
            return pre_h126_six()(hand,target,history,seat,rng)
        return hand[0] if len(hand)==1 else H272Opening(self.players,self.mode)(
            hand,target,history,seat,rng)


def cohort(players,start,n=GAMES,audit=10):
    if players not in CUT or start not in SEEDS[players] or not 2<=n<=GAMES:
        raise ValueError("H272 frozen independent FIVE/SIX cohorts only")
    from standard_champions import champion_standard
    counts=Counter()
    examples={}
    for k in range(n):
        seed=start+k
        physical=deal(players,Random(seed))
        if tuple(map(len,physical))!=SIZES[players]:
            raise AssertionError("incorrect one-card original deal")
        old,reference=play(physical,champion_standard(players),
                           Random(seed+10000000),trace=True,cards_per_turn=1)
        if (independent_replay(physical,reference)>10)!=old:
            raise AssertionError("incumbent independently replayed wrong")
        results={}
        for mode in MODES:
            won,trace=play(physical,H272Coherent(players,mode),
                            Random(seed+10000000),trace=True,cards_per_turn=1)
            if (independent_replay(physical,trace)>10)!=won:
                raise AssertionError(("H272 independent replay wrong",seed,mode))
            if reference[:CUT[players]]!=trace[:CUT[players]]:
                raise AssertionError(("H272 changed prefix before cut",seed,mode))
            if any(tuple(seat for seat,_ in moves)!=tuple(range(players))
                   for _,moves,_ in trace):
                raise AssertionError("one attributable card per active player")
            results[mode]=(won,trace)
            counts[mode+"_wins"]+=int(won)
            counts[mode+"_rescues"]+=int(won and not old)
            counts[mode+"_regressions"]+=int(old and not won)
            counts[mode+"_changed_round"]+=int(reference[:cut_plus(players)]!=trace[:cut_plus(players)])
            if won and not old:examples.setdefault(mode+"_rescue",seed)
            if old and not won:examples.setdefault(mode+"_regression",seed)
        counts["games"]+=1
        counts["champion_wins"]+=int(old)
        if len(reference)>CUT[players]:
            t=reference[CUT[players]][0]
            prefix=reference[:CUT[players]]
            if trigger(players,t,prefix):
                counts["trigger_games"]+=1
                actual=[list(hand) for hand in physical]
                for _,moves,_ in prefix:
                    for seat,v in moves:actual[seat].remove(v)
                for mode in MODES:
                    who=privileged(players,t,prefix,mode)
                    counts[mode+"_authorized_holder_count"]+=sum(int(t in actual[s]) for s in who)
                    counts[mode+"_both_authorized_hold_target"]+=int(all(t in actual[s] for s in who))
                if not old:counts["triggered_champion_defeats"]+=1
        if (k+1)%100==0:print("H272_PROGRESS",players,start,k+1,flush=True)
    data={"players":players,"start":start,"games":n,
          "counts":dict(sorted(counts.items())),"witnesses":examples,
          "paired_p":{m:paired_exact_p(counts[m+"_rescues"],
                                      counts[m+"_regressions"]) for m in MODES}}
    print("H272_COMPLETE",json.dumps(data,sort_keys=True),flush=True)
    return data

def cut_plus(players):
    return CUT[players]+1

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    p.add_argument("start",type=int)
    p.add_argument("n",nargs="?",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.players,a.start,a.n)
