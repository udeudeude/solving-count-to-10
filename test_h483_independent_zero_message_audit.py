"""Skeptical independent H483 source and archive tamper probes."""
import unittest
from h483_independent_zero_message_audit import (
    independent_deal, independently_play, records,verify_record,tamper_probe)
from game import deal,play
from standard_champions import champion_standard
from random import Random

class H483AuditTests(unittest.TestCase):
    def test_independent_original_dealer_and_simultaneous_evaluator(self):
        for n in (4,5,6):
            for seed in range(12):
                s=20408700000+10000*n+seed
                hands=independent_deal(n,s)
                self.assertEqual(hands,deal(n,Random(s)))
                a,h=independently_play(hands,n,s,"champion")
                b,g=play(hands,champion_standard(n),Random(s+10000000),
                         trace=True,cards_per_turn=1)
                self.assertEqual((bool(a),h),(b,g))

    def test_original_source_metadata_and_two_game_replays(self):
        allrec=records()
        self.assertEqual(set(allrec),{
            f"{n}:{start}" for n in (4,5,6)
            for start in (20408700000+10000*n,20408701000+10000*n)})
        for rec in allrec.values():
            x=verify_record(rec,2)
            self.assertEqual(x["checked"],2)

    def test_detect_corrupted_and_coordinated_original_bytes(self):
        self.assertTrue(tamper_probe())


    def test_four_short_hand_counterexample_exhaustively(self):
        # FOUR's final row has 2,2,1,1 cards, not a penultimate row.
        # The pilot may DESTROY a short seat's uniquely forced last ten.
        from itertools import product
        cells=wins_min=wins_pilot=rescues=regressions=0
        first_rescue=first_regression=None
        for a,b,c,d in product(range(3),range(3),range(2),range(2)):
            counts=(a,b,c,d)
            if not 1<=sum(counts)<=3:
                continue
            cells+=1
            all_min=(int(a==2)+int(b==2)+c+d)==1
            pilot=(int(a>0)+int(b==2)+c+d)==1
            wins_min+=all_min
            wins_pilot+=pilot
            rescues+=int(pilot and not all_min)
            regressions+=int(all_min and not pilot)
            if pilot and not all_min and first_rescue is None:
                first_rescue=counts
            if all_min and not pilot and first_regression is None:
                first_regression=counts
        self.assertEqual((cells,wins_min,wins_pilot,rescues,regressions),
                         (22,12,9,2,5))
        self.assertEqual(first_rescue,(1,0,0,0))
        self.assertEqual(first_regression,(1,0,0,1))

if __name__=="__main__":
    unittest.main()
