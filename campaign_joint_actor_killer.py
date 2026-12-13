"""Outcome-gated fully decentralized team-policy learning killer test, FOUR/FIVE/SIX.

Each player sees ONLY (own hand, public target, attributable public play,
predeal player ID). Centralized OFFLINE training maximizes legal complete-game
team wins, jointly tuning all seats' same parameter charter. No opponents'
unplayed cards at inference, no after-deal communication, no omniscient
oracle masquerading as a playable strategy.

This is a deliberately inexpensive test of a SHALLOW LINEAR actor family,
not a test of the entire centralized-training paradigm. If it remains far
below qualified champions, abandon this actor family; try explicit belief
modeling, partner-conditioned decision policies instead of more weight tuning.

Frozen training seed: 20653000000 + 1000*n, 100 games per fitness evaluation.
FROZEN NEW independent development cohorts, NOT seen in local exploratory work:
  A = 20653300000 + 1000*n .. +299
  B = 20653400000 + 1000*n .. +299
No championship holdouts. Only original standard 7/6/5 full rounds.
"""
import argparse
from collections import Counter
from math import comb
from random import Random
import json

from game import deal, play

INITIAL_WEIGHTS=(5.0,1.5,0.7,-1.,1.8,2.0,4.0,0.6,-0.5,-5.0,
                 -.3,0.5,1.5,1.0)


class JointActor:
    def __init__(self, players, weights=INITIAL_WEIGHTS, phase=0):
        if players not in (4,5,6): raise ValueError('standard counts only')
        if len(weights)!=14 or not 0<=phase<players:
            raise ValueError('predeal weights and role phase')
        self.players,self.weights,self.phase=players,tuple(weights),phase

    def __call__(self,hand,target,history,seat,rng):
        # Information restriction enforced by signature. Never read a
        # teammate's original or remaining hand or hidden per-deal data.
        mine=Counter(hand)
        public=Counter(v for before,plays,after in history for p,v in plays)
        round_index=len(history)
        stalled=0
        for before,plays,after in reversed(history):
            if before==after==target:stalled+=1
            else:break
        best=None
        for rank in sorted(mine):
            gap=rank-target
            remaining=3-public[rank]
            certified=mine[rank]==remaining
            owner=(rank-1+self.phase+stalled)%self.players
            features=(
                gap==0, gap==1, 2<=gap<=3, gap>=4, gap<0,
                seat==owner, certified, mine[rank]>1, remaining==2,
                remaining==1 and gap>0, rank/10.,
                min(4,abs(gap))/4.,
                round_index>=((7 if self.players==4 else 30//self.players)-2) and gap==0,
                seat==owner and gap==0
            )
            score=sum(w*(int(x) if isinstance(x,bool) else x)
                      for w,x in zip(self.weights,features))
            if gap>0 and remaining==1:
                score-=30.0   # never destroy final future copy unless forced
            candidate=(score,-rank,rank)
            if best is None or candidate>best:
                best=candidate
        return best[-1]


def wins(players,policy,start,games):
    return sum(play(deal(players,Random(start+i)),policy,
                    Random(start+i+10000000),cards_per_turn=1)
               for i in range(games))


def train(players):
    start=20653000000+players*1000
    rng=Random(start+players)
    pool=[(INITIAL_WEIGHTS,phase) for phase in range(players)]
    best=(INITIAL_WEIGHTS,0)
    records=[]
    for generation in range(4):
        pool.extend((
            tuple(w+rng.gauss(0,1.5) for w in best[0]),
            rng.randrange(players)
        ) for j in range(12))
        scored=[(wins(players,JointActor(players,*policy),start,100),policy)
                for policy in pool]
        scored.sort(reverse=True,key=lambda x:x[0])
        best=scored[0][1]
        pool=[params for outcome,params in scored[:3]]
        records.append(scored[0][0])
    return JointActor(players,*best),tuple(records)


def pair(new,old):
    rescues=sum(a and not b for a,b in zip(new,old))
    regressions=sum(b and not a for a,b in zip(new,old))
    m=rescues+regressions
    p=min(1.0,2.0*sum(comb(m,k) for k in
                       range(min(rescues,regressions)+1))/2**m) if m else 1.0
    return {'rescues':rescues,'regressions':regressions,'exact_two_sided_p':p}


def evaluate(players,trained,start,games=300):
    if start not in (20653300000+players*1000,20653400000+players*1000):
        raise ValueError('frozen fresh development seeds only')
    base=JointActor(players)
    flags={'untrained':bytearray(),'learned':bytearray()}
    for i in range(games):
        seed=start+i
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==((8,8,7,7) if players==4
                                       else (30//players,)*players)
        assert Counter(x for h in hands for x in h)==Counter(
            {v:3 for v in range(1,11)})
        for name,policy in [('untrained',base),('learned',trained)]:
            won,hist=play(hands,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            assert won or len(hist)==(7 if players==4 else 30//players)
            assert len(hist)<= (7 if players==4 else 30//players)
            # Reconstruct every actual physical simultaneous play independent
            # of the original policy and target arithmetic.
            residual=[Counter(h) for h in hands]
            target=1
            for before,moves,after in hist:
                assert before==target
                assert tuple(s for s,_ in moves)==tuple(range(players))
                for seat,val in moves:
                    assert residual[seat][val]>0
                    residual[seat][val]-=1
                freq=Counter(v for _,v in moves)
                while target<=10 and freq[target]==1:target+=1
                assert after==target
            assert won==(target>10)
            flags[name].append(int(won))
    result={'players':players,'games':games,'start':start,
            'wins':{k:sum(v) for k,v in flags.items()},
            'paired_learned_vs_untrained':pair(flags['learned'],flags['untrained']),
            'flags_hex':{k:bytes(v).hex() for k,v in flags.items()},
            'legal_private_actor_only':True,
            'original_30_card_independent_replay':True,
            'championship_holdouts_used':False}
    print('JOINT_ACTOR_COMPLETE '+json.dumps(result,sort_keys=True),flush=True)
    return result


def run(players):
    learner,learning_curve=train(players)
    print('JOINT_ACTOR_TRAIN '+json.dumps({
        'players':players,'wins_per_100_train':learning_curve,
        'final_phase':learner.phase,'final_weights':learner.weights,
        'training_seed':20653000000+players*1000},sort_keys=True),flush=True)
    for start in (20653300000+players*1000,20653400000+players*1000):
        evaluate(players,learner,start)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--players',type=int,required=True,choices=(4,5,6))
    args=parser.parse_args()
    run(args.players)
