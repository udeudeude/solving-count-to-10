"""Skeptical tests of H295: exact projected observation, public roles, physical play."""
import unittest
from collections import defaultdict
from itertools import product
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h292_dual_opening import SIZES,DEN,worlds,optimize,H292DualOpening
from h295_posterior_repair import (
    conditioned_worlds,public_claimants,score_subset,
    H295PosteriorRepair,COLLISION_PENALTY)

class H295Skeptical(unittest.TestCase):
    def test_partition_exact_source_deck_and_support(self):
        for n in (4,5,6):
            t=optimize(n)[0]
            groups=defaultdict(int)
            for cs,w in worlds(n):
                observed=tuple(t[s][cs[s]] for s in range(n))
                groups[observed]+=w
            self.assertEqual(sum(groups.values()),DEN)
            for observed,mass in groups.items():
                self.assertEqual(sum(w for _,w in
                    conditioned_worlds(n,observed)),mass)
                self.assertGreater(mass,0)
                for cs,_ in conditioned_worlds(n,observed):
                    self.assertEqual(tuple(t[s][cs[s]]
                        for s in range(n)),observed)

    def test_role_optimization_exact_with_private_certificate(self):
        for n in (4,5,6):
            groups={}
            t=optimize(n)[0]
            for cs,_w in worlds(n):
                symbol=tuple(t[s][cs[s]] for s in range(n))
                groups.setdefault(symbol,0)
            # Fixed deterministic subset of public situations, not a search
            # over winning empirical deals.
            symbols=sorted(groups)[:4]+sorted(groups)[-4:]
            for symbol in symbols:
                for target in (1,2):
                    rows=conditioned_worlds(n,symbol)
                    owners,info=public_claimants(n,symbol,target)
                    best=None
                    for bits in product((0,1),repeat=n):
                        subset=tuple(i for i,x in enumerate(bits) if x)
                        h,c,z=score_subset(rows,symbol,target,subset)
                        result=h-COLLISION_PENALTY*c
                        best=result if best is None else max(best,result)
                    self.assertEqual(
                        info['hit']-COLLISION_PENALTY*info['collision'],best)
                    self.assertEqual(info['mass'],sum(w for _,w in rows))
                    self.assertEqual(
                        info['hit']+info['collision']+info['silent'],
                        info['mass'])
                    self.assertEqual(owners,public_claimants(
                        n,symbol,target)[0])

    def test_monopoly_certificates_and_private_available_cards(self):
        for n in (4,5,6):
            policy=H295PosteriorRepair(n)
            for j in range(20):
                seed=2040959000+n*100+j
                hands=deal(n,Random(seed))
                win,tr=play(hands,policy,Random(seed+10000000),
                            trace=True,cards_per_turn=1)
                self.assertEqual((independent_replay(hands,tr)>10),win)
                self.assertEqual(tuple(map(len,hands)),SIZES[n])
                alt=H292DualOpening(n)
                _won,h2=play(hands,alt,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
                self.assertEqual(tr[0],h2[0])
                if len(tr)>1 and tr[0][2] in (1,2):
                    target=tr[0][2]
                    for s,h in enumerate(hands):
                        # Remaining rank copies known from the original hand
                        # and the own first-turn play, but no opponent hand
                        # may be consulted by the live policy.
                        spent=sum(v==target for _seat,v in tr[0][1])
                        first=dict(tr[0][1])[s]
                        remains=h.count(target)-(first==target)
                        if remains>0 and remains==3-spent:
                            self.assertEqual(dict(tr[1][1])[s],target)

    def test_impossible_observations_and_higher_round_fallback(self):
        policy=H295PosteriorRepair(6)
        with self.assertRaises(ValueError):
            conditioned_worlds(6,(1,)*6)
        with self.assertRaises(ValueError):
            public_claimants(6,(0,)*6,3)
        self.assertEqual(policy.players,6)
        self.assertEqual(H295PosteriorRepair(4).players,4)

if __name__=='__main__':
    unittest.main()
