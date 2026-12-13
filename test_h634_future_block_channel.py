"""Skeptical physical-card, complement and engine checks for H634."""
import unittest
from math import comb,prod,log2
from collections import Counter
from random import Random
from h634_future_block_channel import (
    SIZES,CASES,measure,analyze,compositions,claimant,
)
from game import deal,play,lowest
from final_round_reservation import independent_replay

class H634Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results=analyze()["cases"]

    def test_original_standard_engine_horizon_and_legal_attribution(self):
        for n,horizon in ((4,7),(5,6),(6,5)):
            for seed in range(10):
                hands=deal(n,Random(20634000000+n*100+seed))
                self.assertEqual(tuple(map(len,hands)),SIZES[n])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won,history=play(hands,lowest,Random(seed),trace=True,
                                 cards_per_turn=1)
                self.assertLessEqual(len(history),horizon)
                if not won:self.assertEqual(len(history),horizon)
                self.assertEqual(independent_replay(hands,history)>10,won)
                for _before,row,_after in history:
                    self.assertEqual(tuple(seat for seat,_v in row),
                                     tuple(range(n)))

    def test_exact_original_physical_27_card_complements(self):
        for n,_ in CASES:
            for k in range(1,10):
                q=measure(SIZES[n],k,(0,))
                self.assertEqual(q["mass"],comb(30,3)*comb(27,3*k))

    def test_h633_one_future_rank_independently_reproduced(self):
        expected={(4,1):.0007439135527429475,
                  (4,2):.001151949848933187,
                  (5,1):.001664034116952353,
                  (6,3):.00258786353937819}
        for c in self.results:
            self.assertAlmostEqual(c["curve"][0]["increment"],
                  expected[c["players"],c["second_nominee"]],places=10)
            self.assertEqual(c["curve"][0]["mass"],11875500)

    def test_full_future_block_is_rank_one_complement(self):
        expected={(4,1):.169216,(4,2):.227040,
                  (5,1):.339051,(6,3):.455916176547958}
        for c in self.results:
            p,j=c["players"],c["second_nominee"]
            self.assertAlmostEqual(c["curve"][-1]["increment"],
                                   expected[p,j],delta=2e-6)
            self.assertEqual(c["curve"][-1]["mass"],4060)

    def test_nonlinear_increment_and_own_sender_zero(self):
        for c in self.results:
            rows=c["curve"]
            self.assertEqual([r["k"] for r in rows],list(range(1,10)))
            self.assertTrue(all(a["increment"]<b["increment"]
                                for a,b in zip(rows,rows[1:])))
            self.assertGreater(rows[-1]["increment"],50*rows[0]["increment"])
            self.assertTrue(all(abs(r["extra_nominee_private_increment"])<1e-8
                                for r in rows))

    def test_independent_direct_kullback_leibler_six_near_future(self):
        # Skeptical independent formula: sum p(y,B,own) log2
        # [p(y,B|own)/(p(y|own)*p(B|own))], NOT the main module's
        # four-entropy identity. Six-player ranks2..5 pooled, receiver2.
        sizes=SIZES[6]; k=4; receiver=2
        for nominees in ((0,),(0,3)):
            joint=Counter(); ly=Counter(); lb=Counter(); lm=Counter()
            mass=0
            for a in compositions(3,sizes):
                rem=tuple(h-x for h,x in zip(sizes,a))
                w_a=prod(comb(h,x) for h,x in zip(sizes,a))
                y=claimant(a,nominees)
                for b in compositions(3*k,rem):
                    w=w_a*prod(comb(r,x) for r,x in zip(rem,b))
                    own=(a[receiver],b[receiver])
                    joint[own,y,b]+=w
                    ly[own,y]+=w
                    lb[own,b]+=w
                    lm[own]+=w
                    mass+=w
            assert mass==comb(30,3)*comb(27,12)
            direct=sum((w/mass)*log2(
                (w*lm[own])/(ly[own,y]*lb[own,b]))
                for (own,y,b),w in joint.items())
            entropy_formula=measure(sizes,k,nominees)["bits_per_receiver"][receiver]
            self.assertAlmostEqual(direct,entropy_formula,places=9)

    def test_complement_count_dual_physical_enumerator(self):
        # Choose 3 EXCLUDED rank cards, rather than the 24 future cards.
        # Their complement is the exact physical 24-card subset (k=8).
        sizes=SIZES[6]; mass=0; profiles=0
        for a in compositions(3,sizes):
            remain=tuple(h-x for h,x in zip(sizes,a))
            wa=prod(comb(h,x) for h,x in zip(sizes,a))
            for c in compositions(3,remain):
                b=tuple(r-v for r,v in zip(remain,c))
                self.assertEqual(sum(b),24)
                mass+=wa*prod(comb(r,v) for r,v in zip(remain,c))
                profiles+=1
        self.assertEqual(mass,comb(30,3)*comb(27,24))
        self.assertEqual(profiles,measure(sizes,8,(0,3))["profiles"])
        self.assertAlmostEqual(measure(sizes,8,(0,3))["mean_bits"],
                               1.064913,places=5)

if __name__=="__main__":unittest.main()
