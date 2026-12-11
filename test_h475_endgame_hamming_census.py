"""Independent skeptical theorem, original rule, and physical-deck tests for H475."""
import unittest
from itertools import product
from random import Random

from game import deal, play
from h475_endgame_hamming_census import (
    PHASE, LIMIT, STARTS, advance, residual_after_prefix,
    terminal_score, hypercube, cohort)


def independent_reference(players, target, hands, response):
    """No H475 advance/terminal functions: independently reproduce each row."""
    remain = []
    for hand, selection in zip(hands, response):
        h = list(hand)
        if selection not in h:
            raise ValueError("absent response")
        h.remove(selection)
        remain.append(h)
    t = target
    while t <= 10 and list(response).count(t) == 1:
        t += 1
    if t > 10:
        return True
    if players == 4:
        return False
    forced = [h[0] for h in remain]
    while t <= 10 and forced.count(t) == 1:
        t += 1
    return t > 10


class H475HypercubeTests(unittest.TestCase):
    def test_original_physical_horizon(self):
        self.assertEqual(PHASE, {4:6, 5:4, 6:3})
        self.assertEqual(LIMIT, {4:7, 5:6, 6:5})
        for n in (4,5,6):
            original = deal(n, Random(10000+n))
            self.assertEqual(tuple(map(len, original)),
                             (8,8,7,7) if n==4 else (30//n,)*n)
            self.assertEqual(tuple(len(h)-PHASE[n] for h in original),
                             (2,2,1,1) if n==4 else (2,)*n)
        hands = deal(4, Random(9))
        won,hist=play(hands,lambda hand,target,history,seat,rng: min(hand),
                      cards_per_turn=1,trace=True)
        self.assertFalse(won)
        self.assertEqual(len(hist),7)
        rem = residual_after_prefix(hands, hist, 7)
        self.assertEqual(tuple(map(len,rem)),(1,1,0,0))

    def test_exact_four_one_vs_two_flips_and_impossibility(self):
        one = hypercube(4,8,((2,8),(2,8),(9,),(10,)),(8,8,9,10))
        self.assertEqual(one["dimension"],2)
        self.assertEqual(one["vertices"],4)
        self.assertEqual(one["winning_count"],2)
        self.assertEqual(set(one["winning_masks"]),{1,2})
        self.assertEqual(one["distance"],1)
        two = hypercube(4,8,((2,8),(3,9),(7,),(10,)),(2,3,7,10))
        self.assertEqual(two["winning_masks"],(3,))
        self.assertEqual(two["distance"],2)
        dead=hypercube(4,8,((2,8),(3,9),(7,),(7,)),(2,3,7,7))
        self.assertIsNone(dead["distance"])
        self.assertEqual(dead["winning_count"],0)

    def test_duplicate_physical_ranks_do_not_create_false_bits(self):
        four=hypercube(4,8,((8,8),(2,9),(7,),(10,)),(8,9,7,10))
        self.assertEqual(four["dimension"],1)
        self.assertEqual(four["distance"],0)
        for n, hands in (
            (5,((8,8),(9,9),(10,10),(1,1),(2,2))),
            (6,((8,8),(9,9),(10,10),(1,1),(2,2),(3,3)))
        ):
            actual=tuple(h[0] for h in hands)
            ans=hypercube(n,8,hands,actual)
            self.assertEqual(ans["dimension"],0)
            self.assertEqual(ans["winning_count"],1)
            self.assertEqual(ans["distance"],0)

    def test_full_independent_terminal_oracle_grid(self):
        rng=Random(145475)
        tested={4:0,5:0,6:0}
        for n in (4,5,6):
            for _ in range(250):
                sizes=(2,2,1,1) if n==4 else (2,)*n
                hands=tuple(tuple(sorted(rng.randint(1,10)
                                          for _ in range(s)))
                            for s in sizes)
                options=[tuple(sorted(set(h))) for h in hands]
                for target in (1,3,7,8,10):
                    for action in product(*options):
                        independent=independent_reference(n,target,hands,action)
                        self.assertEqual(
                            terminal_score(n,target,hands,action),independent)
                        tested[n]+=1
                    actual=tuple(opt[rng.randrange(len(opt))]
                                 for opt in options)
                    result=hypercube(n,target,hands,actual)
                    self.assertLessEqual(result["winning_count"],2**result["dimension"])
                    scored=[]
                    for profile in product(*options):
                        scored.append((profile,independent_reference(
                            n,target,hands,profile)))
                    best=min((sum(a!=b for a,b in zip(actual,profile))
                              for profile,win in scored if win),
                             default=None)
                    self.assertEqual(result["distance"],best)
        self.assertTrue(all(tested[n]>=1000 for n in tested))

    def test_no_live_hidden_hand_access_and_replayed_original_small_blocks(self):
        for n in (4,5,6):
            out=cohort(n,STARTS[n][0],games=2)
            self.assertEqual(out["games"],2)
            self.assertTrue(out["original_deal_and_fully_replayed"])
            self.assertEqual(len(bytes.fromhex(out["flags_hex"]["champion"])),2)
            self.assertGreaterEqual(out["wins"]["oracle"],out["wins"]["champion"])
            self.assertGreaterEqual(out["wins"]["oracle"],out["wins"]["one_flip"])


if __name__=="__main__":
    unittest.main()
