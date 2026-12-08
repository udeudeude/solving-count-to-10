"""H291 FOUR: exact mincut at target ten in H262's original-deck posterior.

No postdeal communication; runtime sees only own hand, public attributed
plays and preagreed graph-cut response tables. The opponent hands in
enumerated worlds are HYPOTHETICAL prior support, never live hidden hands.
"""
from collections import Counter,defaultdict,deque
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random
import argparse,json

from h128_four_true_prior import compatible,subtract,weight_of_world,winner
from h262_public_ten_mutex import H262Opening,h262_plan,TERMINAL
from game import deal,play
from final_round_reservation import independent_replay
from h256_terminal_ten_public_lottery import paired_exact_p
from standard_champions import champion_standard

SEEDS=(2034919100,2034929100)
GAMES=600

def mincut(unary,links):
    """Exact integer s-t cut for energy sum(c*x)+sum(w*abs(x-y)).

    x=1 means source-side. Costs may have large ORIGINAL-deal weights,
    so use integer capacities throughout (no float rounding).
    """
    from collections import deque
    n=len(unary);source=n;sink=n+1
    graph=[[] for _ in range(n+2)]
    def add(a,b,c):
        if c<0:raise AssertionError("negative cut capacity")
        graph[a].append([b,len(graph[b]),c])
        graph[b].append([a,len(graph[a])-1,0])
    for u,v,w in links:
        add(u,v,w);add(v,u,w)
    for u,c in enumerate(unary):
        if c>0:add(u,sink,c)
        if c<0:add(source,u,-c)
    while True:
        level=[-1]*len(graph);level[source]=0
        queue=deque([source])
        while queue:
            u=queue.popleft()
            for v,_rev,cap in graph[u]:
                if cap>0 and level[v]<0:
                    level[v]=level[u]+1;queue.append(v)
        if level[sink]<0:break
        offset=[0]*len(graph)
        def dfs(u,limit):
            if u==sink:return limit
            while offset[u]<len(graph[u]):
                edge=graph[u][offset[u]]
                v,rev,cap=edge
                if cap>0 and level[v]==level[u]+1:
                    amount=dfs(v,min(limit,cap))
                    if amount:
                        edge[2]-=amount
                        graph[v][rev][2]+=amount
                        return amount
                offset[u]+=1
            return 0
        while dfs(source,10**60):
            pass
    seen={source};queue=deque([source])
    while queue:
        u=queue.popleft()
        for v,_rev,cap in graph[u]:
            if cap>0 and v not in seen:
                seen.add(v);queue.append(v)
    return tuple(int(v in seen) for v in range(n))


@lru_cache(maxsize=256)
def h291_plan(public):
    """Original physical initial-deal posterior under the H262 opening.

    The public prefix under H262 MUST be modeled using H262Opening rather
    than H220's or H260's earlier-reference likelihood. This enumerates
    original 30-card weighted deals; no live true opponent card is queried.
    """
    public=tuple(public)
    if len(public)!=6 or any(tuple(p for p,_ in moves)!=(0,1,2,3)
                             for _,moves,_ in public):
        raise ValueError("original FOUR public 6-round actions required")
    shown=Counter(v for _,moves,_ in public for _,v in moves)
    remaining=tuple(3-shown[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=6:
        raise ValueError("physical remaining rank counts invalid")
    reference=H262Opening()
    pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                if subtract(remaining,h) is not None)
    singles=tuple((v,) for v in range(1,11) if remaining[v-1])
    supports=tuple(tuple(h for h in (pairs if s<2 else singles)
                         if compatible(public,s,h,reference))
                   for s in range(4))
    if any(not hs for hs in supports):
        raise AssertionError("H262 empty original-deck private support")
    worlds=[]
    for h0 in supports[0]:
        l0=subtract(remaining,h0)
        for h1 in supports[1]:
            l1=subtract(l0,h1)
            if l1 is None:continue
            for h2 in supports[2]:
                l2=subtract(l1,h2)
                if l2 is None:continue
                for h3 in supports[3]:
                    l3=subtract(l2,h3)
                    if l3 is None or any(l3):continue
                    hands=(h0,h1,h2,h3)
                    weight=weight_of_world(public,hands,remaining,"initial")
                    payoff=tuple(winner(public[-1][2],*hands,a,b)
                                 for a in h0 for b in h1)
                    if weight<=0 or len(payoff)!=4:
                        raise AssertionError("H262 invalid world physical multiplicity")
                    worlds.append((h0,h1,weight,payoff))
    if not worlds:
        raise AssertionError("H262 no possible original dealt hands")
    types={s:sorted({w[s] for w in worlds}) for s in (0,1)}
    grouped={s:defaultdict(list) for s in (0,1)}
    for w in worlds:
        grouped[0][w[0]].append(w)
        grouped[1][w[1]].append(w)
    def start(label):
        pair={"low":(0,0),"high":(1,1),"low_high":(0,1),"high_low":(1,0)}[label]
        return {s:{h:pair[s] for h in types[s]} for s in (0,1)}
    def evaluate(actions):
        return sum(weight*pay[2*actions[0][h0]+actions[1][h1]]
                   for h0,h1,weight,pay in worlds)
    def improve(actions,order):
        for _ in range(4):
            swaps=0
            for s in order:
                for hand in types[s]:
                    if hand[0]==hand[1]:continue
                    values=[0,0]
                    for h0,h1,weight,payoff in grouped[s][hand]:
                        other=actions[1-s][h1 if s==0 else h0]
                        for action in (0,1):
                            key=2*action+other if s==0 else 2*other+action
                            values[action]+=weight*payoff[key]
                    if values[0]!=values[1]:
                        new=int(values[1]>values[0])
                        swaps+=int(actions[s][hand]!=new)
                        actions[s][hand]=new
            if swaps==0:break
        return actions
    best_actions=start("low")
    best_score=evaluate(best_actions)
    for name in ("low","high","low_high","high_low"):
        for order in ((0,1),(1,0)):
            trial=improve(start(name),order)
            score=evaluate(trial)
            if score>best_score:
                best_score=score
                best_actions=trial
    # H291: at target 10, all four seventh-round and two eighth-round
    # physical plays matter. A flexible pair has exactly one 10.
    # TWO flexible long-seat responses interact as XOR when neither
    # short seat has 10, or NAND when one short seat has 10.
    # After complementing seat1's binary choice, EVERY joint potential
    # is attractive (supermodular). Therefore exact global optimization
    # reduces to an INTEGER s-t MINCUT, not heuristic coordinate descent.
    incumbent_score=best_score
    graph_edges=0
    if public[-1][2]==10:
        t0=types[0];t1=types[1]
        n0=len(t0)
        nodes=({h:i for i,h in enumerate(t0)},
               {h:n0+i for i,h in enumerate(t1)})
        unary=[0]*(len(t0)+len(t1))
        edges=[]
        def move_idx(hand,wants_ten):
            if 10 not in hand or hand[0]==hand[1]:return 0
            ten_idx=hand.index(10)
            return ten_idx if wants_ten else 1-ten_idx
        for h0,h1,weight,pay in worlds:
            # z is COMPLEMENT of seat1 first-ten choice y.
            def benefit(x,z):
                return weight*pay[2*move_idx(h0,x)+move_idx(h1,not z)]
            g00=benefit(0,0)
            g01=benefit(0,1)
            g10=benefit(1,0)
            g11=benefit(1,1)
            w=g00+g11-g01-g10
            if w<0:
                raise AssertionError(("target-ten anti-ferromagnetic proof contradicted",
                                      public,h0,h1,w))
            # Maximize g00+a*x+b*z+w*x*z. Multiplying -g by 2,
            # using 2*x*z=x+z-|x-z|, gives unary costs
            # -2a-w, -2b-w and a nonnegative cut-edge cost w.
            a=g10-g00;b=g01-g00
            u=nodes[0][h0];v=nodes[1][h1]
            unary[u]+=-2*a-w
            unary[v]+=-2*b-w
            if w:
                edges.append((u,v,w))
                graph_edges+=1
        labels=mincut(unary,edges)
        exact={s:dict(best_actions[s]) for s in (0,1)}
        for s in (0,1):
            for h in types[s]:
                if 10 in h and h[0]!=h[1]:
                    desired=labels[nodes[s][h]] if s==0 else 1-labels[nodes[s][h]]
                    exact[s][h]=move_idx(h,desired)
        exact_score=evaluate(exact)
        if exact_score<best_score:
            raise AssertionError(("graph mincut lower than heuristic",exact_score,best_score))
        if exact_score>best_score:
            best_actions=exact
            best_score=exact_score
    mass=sum(w[2] for w in worlds)
    if not 0<=best_score<=mass:
        raise AssertionError("invalid H262 Bayesian expected payoff")
    return ({s:{h:h[best_actions[s][h]] for h in types[s]} for s in (0,1)},
            (len(worlds),mass,best_score,incumbent_score,graph_edges))


@dataclass(frozen=True)
class H291GraphCutFour:
    def __call__(self, hand, target, history, seat, rng):
        if len(hand)==1:
            return hand[0]
        if len(history)<TERMINAL:
            return H262Opening()(hand,target,history,seat,rng)
        if len(history)==TERMINAL and seat in (0,1) and len(hand)==2:
            tables,_info=h291_plan(tuple(history))
            own=tuple(sorted(hand))
            if own not in tables[seat]:
                raise AssertionError(("H262 physical own hand absent from its posterior",seat,own))
            chosen=tables[seat][own]
            if chosen not in hand:
                raise AssertionError("H262 nonphysical action")
            return chosen
        return H262Opening()(hand,target,history,seat,rng)



def cohort(start,n=GAMES):
    if start not in SEEDS or not 2<=n<=GAMES:
        raise ValueError("frozen H291 original-four cohort only")
    champion=champion_standard(4)
    contender=H291GraphCutFour()
    counts=Counter();witnesses={}
    for k in range(n):
        seed=start+k
        hands=deal(4,Random(seed))
        assert tuple(map(len,hands))==(8,8,7,7)
        old,ot=play(hands,champion,Random(seed+10000000),
                    trace=True,cards_per_turn=1)
        new,nt=play(hands,contender,Random(seed+10000000),
                    trace=True,cards_per_turn=1)
        assert ot[:TERMINAL]==nt[:TERMINAL]
        for win,trace in ((old,ot),(new,nt)):
            assert (independent_replay(hands,trace)>10)==win
            for round_ix,(_t,moves,_a) in enumerate(trace):
                assert tuple(s for s,_ in moves)==tuple(
                    i for i,h in enumerate(hands) if len(h)>round_ix)
        counts["games"]+=1
        counts["champion_wins"]+=int(old)
        counts["challenger_wins"]+=int(new)
        counts["rescues"]+=int(new and not old)
        counts["regressions"]+=int(old and not new)
        counts["changed_traces"]+=int(ot!=nt)
        if new and not old:witnesses.setdefault("rescue",seed)
        if old and not new:witnesses.setdefault("regression",seed)
        if len(ot)>TERMINAL:
            public=tuple(ot[:TERMINAL])
            _tables,info=h291_plan(public)
            if public[-1][2]==10:
                counts["rank_ten_prefixes"]+=1
                counts["strict_posterior_gains"]+=int(info[2]>info[3])
                counts["exact_gain_conditional_sum"]+=(info[2]-info[3])/info[1]
                counts["graph_edges"]+=info[4]
        if k%100==99:print("H291_PROGRESS",start,k+1,flush=True)
    result={"players":4,"start":start,"games":n,
            "counts":dict(sorted(counts.items())),
            "witnesses":witnesses,
            "exact_p":paired_exact_p(counts["rescues"],counts["regressions"])}
    print("H291_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=SEEDS)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games)
