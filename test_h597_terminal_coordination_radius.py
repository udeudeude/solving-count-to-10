"""Independent skepticism for H597's exact two-row retrospective physical atlas."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h597_terminal_coordination_radius import (
    ROUNDS, case_original, enumerate_tail, independent_physical_replay,
    residual, source_cases, step, study)


def separate_count(t, row):
    """An independent rank-chain implementation, without H597's step."""
    occurrences = Counter(row)
    for x in range(t, 11):
        if occurrences[x] != 1:
            return x
    return 11


class H597SkepticalTests(unittest.TestCase):
    def test_original_physical_game_and_source_selection(self):
        for n, expected in [(4,12),(5,15),(6,30)]:
            case_list = source_cases(n)
            self.assertEqual(len(case_list), expected)
            self.assertEqual(len({c["seed"] for c in case_list}), expected)
            seed = case_list[0]["seed"]
            original = deal(n, Random(seed))
            self.assertEqual(tuple(map(len, original)),
                             (8,8,7,7) if n==4 else (30//n,)*n)
            won, trace = play(original, champion_standard(n),
                              Random(seed+10000000), cards_per_turn=1, trace=True)
            self.assertFalse(won)
            self.assertEqual(len(trace), ROUNDS[n])
            self.assertLessEqual(independent_replay(original,trace),10)
            result = case_original(n,seed,case_list[0])
            self.assertEqual(result["seed"],seed)
            self.assertGreater(result["min_distance"],0)
            self.assertGreater(result["winning_joint_rows"],0)
            self.assertLessEqual(result["legal_joint_rows"],{4:36,5:32,6:64}[n])

    def test_independent_target_chain_crosscheck(self):
        for n in (4,5,6):
            for seed in (21112220000+n,21112220100+n):
                physical=deal(n, Random(seed))
                left=[list(h) for h in physical]
                target=1
                for rowno in range(ROUNDS[n]):
                    row=[left[s][0] for s in range(n)]
                    self.assertEqual(step(target,row),separate_count(target,row))
                    target=separate_count(target,row)
                    for seat,rank in enumerate(row):
                        left[seat].remove(rank)
                    if target>10:
                        break

    def test_complete_five_slower_win_and_minimum(self):
        from h597_terminal_coordination_radius import source_cases
        c=next(x for x in source_cases(5) if x["seed"]==20589350003)
        result=case_original(5,20589350003,c)
        self.assertEqual(result["min_distance"],1)
        self.assertIn("slower",result["min_distance_tempos"])
        # Existing independent source verification discovered this
        # particular physical pair, not an assumed H597 outcome.
        self.assertEqual(result["champion_penultimate"],[2,3,5,5,7])
        original=deal(5,Random(20589350003))
        _,hist=play(original, champion_standard(5),Random(20599350003),
                    trace=True,cards_per_turn=1)
        prefix=[tuple(v for _s,v in moves) for _before,moves,_after in hist[:4]]
        successful=prefix+[(2,3,5,5,10),(9,4,10,8,7)]
        self.assertGreater(independent_physical_replay(original,successful),10)

    def test_synthetic_distance_hypercube_oracle(self):
        # Verify H597 enumeration versus a SECOND brute physical outcome
        # enumeration with independently computed target progression.
        for n in (4,5,6):
            seed=21112230000+n
            original=deal(n,Random(seed))
            _,trace=play(original,champion_standard(n),
                         Random(seed+10000000),cards_per_turn=1,trace=True)
            if len(trace) < ROUNDS[n]-1:
                continue
            prefix=trace[:ROUNDS[n]-2]
            stock=residual(original,prefix)
            first_t = prefix[-1][2]
            old=tuple(v for _s,v in trace[ROUNDS[n]-2][1])
            # For a winning baseline, minimum distance may equal zero;
            # H597's subject requires an actually fatal observed row.
            if any(separate_count(first_t,row)>10 for row in
                   product(*(set(h) for h in stock))):
                continue
            # Enumerate actual physical winning joint row count directly,
            # avoiding H597's logic, then compare only on losing baselines.
            raw=0
            for row in product(*(sorted(set(h)) for h in stock)):
                new_t=separate_count(first_t,row)
                if new_t>10:
                    raw+=1
                    continue
                left=[list(h) for h in stock]
                for s,v in enumerate(row):
                    left[s].remove(v)
                if any(separate_count(new_t,last)>10 for last in
                       product(*(sorted(set(h)) for h in left))):
                    raw+=1
            if raw==0:
                continue
            old_t=separate_count(first_t,old)
            left=[list(h) for h in stock]
            for s,v in enumerate(old):
                left[s].remove(v)
            old_can_win=old_t>10 or any(
                separate_count(old_t,last)>10 for last in
                product(*(sorted(set(h)) for h in left)))
            if not old_can_win:
                result=enumerate_tail(stock,first_t,old)
                self.assertEqual(result["winning_joint_rows"],raw)
                self.assertGreater(result["min_distance"],0)

    def test_four_cannot_use_eighth_round(self):
        physical=deal(4,Random(21112239999))
        n=4
        row=[tuple(hand[k] for hand in physical) for k in range(7)]
        self.assertEqual(len(row),7)
        # An eighth fabricated winner is rejected regardless of ranks.
        with self.assertRaises(AssertionError):
            independent_physical_replay(physical,row+[row[-1]])


if __name__ == "__main__":
    unittest.main()
