"""Independent shuffled physical decks and exact C++ checks for H543."""
import re
import subprocess
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from random import Random
from game import deal,play
from h543_four_rank_mask_trial import BASE,BEST,RISK,first_row,role_pick

EXACT={
 4:(885457817460216,6423296287122000,5),
 5:(159830977008646944,1370874167589326400,31),
 6:(9904646354024822400,88832646059788350720,15),
}
class H543Tests(unittest.TestCase):
    def test_exhaustive_atlas_fixed_integer_numerators(self):
        with tempfile.TemporaryDirectory() as folder:
            exe=str(Path(folder)/'h543')
            subprocess.run(['g++','-O3','-std=c++17','-o',exe,
                            'h543_four_rank_tail.cpp'],check=True)
            out=subprocess.check_output([exe],text=True)
        for n,(numer,denom,mask) in EXACT.items():
            m=re.search(rf'H543_BEST count={n} charts=\d+ baseline=\d+/\d+ best=(\d+)/(\d+) best_mask=(\d+)',out)
            self.assertIsNotNone(m)
            self.assertEqual(tuple(map(int,m.groups())),(numer,denom,mask))
            rows=[row for row in out.splitlines()
                  if row.startswith('H543_CHART count='+str(n)+' ')]
            self.assertEqual(len(rows),2**n)
            seen=[int(re.search(r'mask=(\d+)',row).group(1)) for row in rows]
            self.assertEqual(set(seen),set(range(2**n)))

    def test_private_only_card_legality_and_first_row_replay(self):
        for n in BASE:
            for seed in range(20412000000,20412000080):
                hands=deal(n,Random(seed))
                for mask in (BEST[n],RISK[n]):
                    for seat,hand in enumerate(hands):
                        selected=role_pick(tuple(hand),seat,n,mask)
                        self.assertIn(selected,hand)
                        for _ in range(2):
                            # Reading only the acting hand: foreign permutations
                            # cannot affect a fixed player's selection.
                            foreign=[list(reversed(h)) if s!=seat else h
                                     for s,h in enumerate(hands)]
                            self.assertEqual(selected,role_pick(tuple(foreign[seat]),seat,n,mask))
                for mode in ('champion','best_four','low_extinction'):
                    moves,metric,target=first_row(hands,n,mode,seed)
                    self.assertEqual(tuple(seat for seat,_ in moves),tuple(range(n)))
                    self.assertEqual(int(target>=5),metric['through4'])
                    self.assertTrue(all(rank in hands[seat] for seat,rank in moves))

    def test_independent_random_deal_convergence_to_exact_atlas(self):
        # Entirely different enumeration: Python shuffles actual full decks,
        # without using the C++ rank-color hypergeometric recurrence.
        for n,(numer,denom,_) in EXACT.items():
            successes=0
            for i in range(15000):
                hands=deal(n,Random(230000000+n*100000+i))
                cnt=Counter(role_pick(tuple(hand),seat,n,BEST[n])
                            for seat,hand in enumerate(hands))
                successes+=int(all(cnt[r]==1 for r in range(1,5)))
            p=numer/denom
            self.assertLess(abs(successes/15000-p),5*(p*(1-p)/15000)**.5)

    def test_standard_engine_round_capacity(self):
        for n in BASE:
            for seed in range(4):
                hands=deal(n,Random(seed))
                _,trace=play(hands,lambda hand,target,hist,seat,rng:min(hand),
                             Random(seed+100),trace=True,cards_per_turn=1)
                self.assertLessEqual(len(trace),7 if n==4 else 30//n)
                for before,moves,after in trace:
                    self.assertEqual(tuple(seat for seat,_ in moves),tuple(range(n)))
                    self.assertTrue(all(1<=rank<=10 for seat,rank in moves))
if __name__=='__main__':unittest.main()
