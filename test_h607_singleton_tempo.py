"""Independent skeptical tests for H607 legal 4/5/6 singleton tempo."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h607_singleton_tempo import (CAP, STARTS, H607SingletonTempo,
                                 tempo_choice, h607_four_plan, paired, cohort)


def fake_public(players):
    # Distinct attributable public rows; exactly two copies of target 4 seen.
    length = CAP[players]-2
    result = []
    for k in range(length):
        row = tuple((s,4 if s==0 and k in (0,1) else 8) for s in range(players))
        result.append((4,row,4))
    return tuple(result)


class H607SkepticTests(unittest.TestCase):
    def test_frozen_round_caps_and_original_physical_deck(self):
        self.assertEqual(CAP,{4:7,5:6,6:5})
        for players in (4,5,6):
            sizes = [8,8,7,7] if players == 4 else [30//players]*players
            for seed in range(12):
                hands=deal(players,Random(20607770000+players*100+seed))
                self.assertEqual(list(map(len,hands)),sizes)
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({v:3 for v in range(1,11)}))

    def test_solo_public_one_copy_and_early_switch(self):
        for players in (5,6):
            history=fake_public(players)
            self.assertEqual(tempo_choice(players,"spend",(4,9),4,
                                          history,0,9),4)
            self.assertEqual(tempo_choice(players,"reserve",(4,9),4,
                                          history,0,4),9)
            self.assertEqual(tempo_choice(players,"reserve",(1,4),4,
                                          history,0,4),1)
            self.assertEqual(tempo_choice(players,"spend",(4,4),4,
                                          history,0,4),4)
            self.assertEqual(tempo_choice(players,"reserve",(3,9),4,
                                          history,0,9),9)
            self.assertEqual(tempo_choice(players,"reserve",(4,9),4,
                                          history[:-1],0,4),4)
            # No reserve/spend intervention if publicly another target exists.
            fresh=tuple((1,tuple((s,8) for s in range(players)),1)
                        for _ in range(CAP[players]-2))
            self.assertEqual(tempo_choice(players,"reserve",(4,9),4,
                                          fresh,0,4),4)
            self.assertEqual(tempo_choice(players,"spend",(4,9),4,
                                          fresh,0,9),9)

    def test_only_relevant_four_seats_can_change(self):
        pub=fake_public(4)
        for s in (0,1):
            self.assertEqual(tempo_choice(4,"spend",(4,8,9),4,pub,s,9),9)
            self.assertEqual(tempo_choice(4,"reserve",(4,9),4,pub,s,4),4)

    def test_invalid_registration_and_frozen_samples(self):
        for bad in (3,7):
            with self.assertRaises(ValueError):
                H607SingletonTempo(bad,"spend")
        with self.assertRaises(ValueError):
            H607SingletonTempo(5,"random")
        with self.assertRaises(ValueError):
            tempo_choice(5,"third",(4,9),4,fake_public(5),0,4)
        with self.assertRaises(ValueError):
            cohort(4,12345,2)
        with self.assertRaises(ValueError):
            cohort(6,STARTS[6][0],1)

    def test_exact_pair_statistics(self):
        self.assertEqual(paired([1,0,1,0],[0,1,1,0])["rescues"],1)
        self.assertEqual(paired([1,0,1,0],[0,1,1,0])["regressions"],1)
        self.assertEqual(paired([1,0,1,0],[0,1,1,0])["exact_p_two_sided"],1)
        self.assertEqual(paired([1,1,1,1],[0,0,0,0])["exact_p_two_sided"],.125)

    def test_private_policy_and_physical_4_5_6_complete_games(self):
        # Checks fully independent engine and unchanged champion prefix.
        for players in (4,5,6):
            for mode in ("spend","reserve"):
                for seed in (20607750000+players,20607760000+players):
                    original=deal(players,Random(seed))
                    before,trace_before=play(original,champion_standard(players),
                        Random(seed+10_000_000),trace=True,cards_per_turn=1)
                    after,trace_after=play(original,H607SingletonTempo(players,mode),
                        Random(seed+10_000_000),trace=True,cards_per_turn=1)
                    self.assertEqual(trace_before[:CAP[players]-2],
                                     trace_after[:CAP[players]-2])
                    self.assertEqual(independent_replay(original,trace_after)>10,after)
                    self.assertLessEqual(len(trace_after),CAP[players])
                    if not after:
                        self.assertEqual(len(trace_after),CAP[players])
                    self.assertTrue(all(tuple(s for s,_v in moves)
                        ==tuple(range(players)) for _,moves,_ in trace_after))

    def test_four_original_posterior_contains_real_private_types(self):
        for mode in ("spend","reserve"):
            seed=20607790004
            original=deal(4,Random(seed))
            _won,trace=play(original,H607SingletonTempo(4,mode),
                             Random(seed+10_000_000),trace=True,cards_per_turn=1)
            if len(trace)>=6:
                table,stats=h607_four_plan(trace[:6],mode)
                self.assertGreater(stats[0],0)
                self.assertGreater(stats[1],0)
                self.assertLessEqual(stats[2],stats[1])
                remaining=[list(h) for h in original]
                for _t,moves,_a in trace[:6]:
                    for s,v in moves:
                        remaining[s].remove(v)
                for seat in (0,1):
                    h=tuple(sorted(remaining[seat]))
                    self.assertIn(h,table[seat])
                    self.assertIn(table[seat][h],h)


if __name__=="__main__":
    unittest.main()
