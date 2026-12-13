"""Independent physical-slot and direct-information skeptics for H635."""
import unittest
from itertools import combinations
from collections import Counter
from math import comb,prod,log2
from h634_future_block_channel import SIZES,compositions,claimant
from h635_success_filtered_future_channel import conditioned,pointwise_selection,analyze,SUCCESS

class H635Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.cases=analyze()["cases"]

    def test_4060_original_slot_triples_and_same_deal_noncausality(self):
        for n,j in ((4,1),(4,2),(5,1),(6,3)):
            seats=tuple(i for i,h in enumerate(SIZES[n]) for _ in range(h))
            flags=Counter()
            for triple in combinations(range(30),3):
                a=tuple(sum(seats[x]==i for x in triple) for i in range(n))
                old=claimant(a,(0,));new=claimant(a,(0,j))
                if a[j]==1:self.assertNotEqual(len(old)==1,len(new)==1)
                else:self.assertEqual(old,new)
                if len(old)==len(new)==1:self.assertEqual(old,new)
                flags[len(old)==1,len(new)==1]+=1
            result=pointwise_selection(SIZES[n],j)
            self.assertEqual(sum(flags.values()),4060)
            self.assertEqual((flags[True,True],flags[True,False],flags[False,True],flags[False,False]),
                             (result["both"],result["old_only"],result["new_only"],result["neither"]))
            self.assertEqual((flags[True,True]+flags[True,False],flags[True,True]+flags[False,True]),SUCCESS[n,j])

    def test_exact_all_success_selected_physical_masses(self):
        for c in self.cases:
            n,j=c["players"],c["extra_nominee"]
            for r in c["curve"]:
                self.assertEqual(r["old_mass"],SUCCESS[n,j][0]*comb(27,3*r["k"]))
                self.assertEqual(r["new_mass"],SUCCESS[n,j][1]*comb(27,3*r["k"]))

    def test_five_six_sign_flip_only_at_last_pooled_rank(self):
        for c in self.cases:
            d=[r["difference"] for r in c["curve"]]
            self.assertEqual(len(d),9)
            if c["players"] in (5,6):
                self.assertTrue(all(x<0 for x in d[:8]))
                self.assertGreater(d[-1],0)
            else:self.assertTrue(all(x>0 for x in d))

    def test_independent_direct_kl_conditional_six_k4(self):
        # Alternative to conditional four-entropy formula; independently
        # sum weighted KL over literal joint event cells in selected deals.
        sizes=SIZES[6];k=4;i=2
        for nominees in ((0,),(0,3)):
            joint=Counter();ly=Counter();lb=Counter();lm=Counter();mass=0
            for a in compositions(3,sizes):
                y=claimant(a,nominees)
                if len(y)!=1:continue
                rem=tuple(s-v for s,v in zip(sizes,a))
                wa=prod(comb(s,v) for s,v in zip(sizes,a))
                for b in compositions(3*k,rem):
                    w=wa*prod(comb(r,v) for r,v in zip(rem,b))
                    own=(a[i],b[i]);mass+=w
                    joint[own,y,b]+=w;ly[own,y]+=w;lb[own,b]+=w;lm[own]+=w
            direct=sum((w/mass)*log2((w*lm[own])/(ly[own,y]*lb[own,b]))
                       for (own,y,b),w in joint.items())
            expected=conditioned(sizes,k,nominees)
            self.assertEqual(mass,expected["mass"])
            self.assertAlmostEqual(direct,expected["per_receiver"][i],places=9)

if __name__=="__main__":unittest.main()
