"""H168 independent exact algebra, original-engine, privacy and multi-count checks."""
import unittest
from itertools import combinations, product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h165_joint_codebook_six import choose_pair, joint_escape_plan
from h168_block_codebook_six import (
    CAP, MAX_BITS, H168BlockSix, block_plan, solve_bipartite)
from standard_champions import champion_standard


def brute_best(singles,interactions):
    keys=sorted(singles)
    best=0
    for bits in product((0,1),repeat=len(keys)):
        chosen={k for k,bit in zip(keys,bits) if bit}
        if len({k[0] for k in chosen})>2:
            continue
        gain=sum(singles[k] for k in chosen)
        gain+=sum(v for (a,b),v in interactions.items()
                  if a in chosen and b in chosen)
        best=max(best,gain)
    return best


class H168Skeptical(unittest.TestCase):
    def test_exact_pair_block_against_exhaustive_integer_problems(self):
        # A (2-bit) seat and two different seats with 2 bits each:
        # even a negative single may be profitable in a large complementary block.
        keys=[(0,(1,2)),(0,(3,4)),(1,(1,3)),(1,(4,5)),
              (2,(1,5)),(2,(2,4))]
        for seed in range(32):
            rng=Random(seed)
            singles={k:rng.randrange(-5,6) for k in keys}
            inter={(a,b):rng.randrange(-8,9)
                   for a,b in combinations(keys,2) if a[0]!=b[0]}
            move,gain,stats=solve_bipartite(singles,inter,3,MAX_BITS)
            self.assertEqual(stats["truncated_pairs"],0)
            self.assertEqual(gain,brute_best(singles,inter),(seed,move))
            self.assertEqual(gain,sum(singles[k] for k in move)+
                sum(v for (a,b),v in inter.items() if a in move and b in move))
            self.assertLessEqual(len({k[0] for k in move}),2)
            self.assertGreaterEqual(gain,stats["h165_gain"])

    def test_strict_and_gate_two_seat_block_beyond_two_flips(self):
        # Three changes produce a gain; neither a single nor a two-flip does.
        a=(0,(1,2)); b=(0,(3,4)); c=(1,(5,6))
        singles={a:-2,b:-2,c:-2}
        inter={(a,c):4,(b,c):4}
        move,gain,stat=solve_bipartite(singles,inter,2)
        self.assertEqual(set(move),{a,b,c})
        self.assertEqual(gain,2)
        self.assertEqual(stat["h165_gain"],0)
        self.assertTrue(stat["better_than_h165"])

    def test_truncation_is_explicit_and_h165_floor_retained(self):
        keys={(seat,(i+1,i+2)): -2 for seat in (0,1)
              for i in range(13)}
        a=(0,(1,2)); b=(1,(1,2))
        inter={(a,b):9}
        move,gain,stat=solve_bipartite(keys,inter,2,max_bits=1)
        self.assertGreater(stat["truncated_pairs"],0)
        self.assertGreaterEqual(gain,stat["h165_gain"])
        self.assertEqual(gain,5)
        self.assertEqual(set(move),{a,b})
        with self.assertRaises(ValueError):
            solve_bipartite(keys,inter,seats=1)

    def test_public_posterior_and_original_six_engine(self):
        champion=champion_standard(6)
        contender=H168BlockSix()
        eligible=0
        for seed in range(968500000,968500012):
            original=deal(6,Random(seed))
            self.assertEqual(tuple(map(len,original)),(5,)*6)
            old,oldtrace=play(original,champion,Random(seed+10000000),
                              trace=True,cards_per_turn=1)
            new,newtrace=play(original,contender,Random(seed+10000000),
                              trace=True,cards_per_turn=1)
            self.assertEqual(oldtrace[:3],newtrace[:3])
            self.assertEqual((independent_replay(original,oldtrace)>10),old)
            self.assertEqual((independent_replay(original,newtrace)>10),new)
            if len(oldtrace)<4: continue
            tables,mass,stats=block_plan(tuple(oldtrace[:3]))
            if not tables: continue
            eligible+=1
            self.assertGreater(mass,0)
            self.assertGreaterEqual(stats["score_h168"],stats["score_h126"])
            self.assertGreaterEqual(stats["gain"],stats["h165_gain"])
            h165,oldmass,h165stats=joint_escape_plan(tuple(oldtrace[:3]))
            self.assertTrue(h165)
            self.assertEqual(mass,oldmass)
            self.assertEqual(stats["score_h126"],h165stats["score_old"])
            self.assertEqual(stats["h165_gain"],h165stats["gain"])
            remaining=[list(h) for h in original]
            for _,moves,_ in oldtrace[:3]:
                for seat,card in moves:
                    remaining[seat].remove(card)
            for seat,hand in enumerate(remaining):
                own=tuple(sorted(hand))
                self.assertIn(own,tables[seat])
                self.assertIn(tables[seat][own],own)
        self.assertGreater(eligible,0)

    def test_all_primary_variants_one_card_unequal_hands(self):
        for count,size in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            hands=deal(count,Random(168000+count))
            self.assertEqual(tuple(map(len,hands)),size)
            won,trace=play(hands,champion_standard(count),trace=True,
                           cards_per_turn=1)
            self.assertEqual(independent_replay(hands,trace)>10,won)
            self.assertTrue(all(
                tuple(seat for seat,_ in moves)==tuple(
                    s for s,h in enumerate(hands) if len(h)>round_index)
                for round_index,(_,moves,_) in enumerate(trace)))


if __name__=="__main__":
    unittest.main()
