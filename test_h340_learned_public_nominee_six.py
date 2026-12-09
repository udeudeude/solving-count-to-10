"""Independent H340 skeptical tests on original NON-DEVELOPMENT seed deals."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h317_six_rank_firewall import H317Opening
from h333_public_nominee_census import public_owner
from h340_learned_public_nominee_six import (
    H340Opening,H340CoherentSix,frozen_training_table,
    h340_plan,cohort,STARTS,GAMES,
)
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay

class H340SkepticalTests(unittest.TestCase):
    def test_pretrained_only_external_deals_and_public_election(self):
        table=frozen_training_table()
        self.assertEqual(table["n"],6)
        self.assertEqual(table["trained_deals"],20000)
        changed=0
        for i in range(80):
            seed=9450000000+i
            physical=deal(6,Random(seed))
            firstmoves=tuple((seat,H317Opening("duplicate_cyclic")(
                tuple(hand),1,(),seat,Random(seed+10000000)))
                for seat,hand in enumerate(physical))
            spent=Counter(v for _seat,v in firstmoves)
            target=1
            while target<=10 and spent[target]==1:target+=1
            if target>10 or spent[target]:continue
            first=(1,firstmoves,target)
            fixed=public_owner(first,6,table,"fixed")
            changed+=int(public_owner(first,6,table,"public_card")!=fixed)
        self.assertGreater(changed,0)

    def test_private_own_hand_only_and_actual_original_deck_support(self):
        checked=0
        for i in range(15):
            seed=9450010000+i
            original=deal(6,Random(seed))
            won,transcript=play(original,H340CoherentSix(),
                Random(seed+10000000),cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(original,transcript)>10,won)
            self.assertTrue(all(len(moves)==6 for _,moves,_ in transcript))
            self.assertLessEqual(len(transcript),5)
            if len(transcript)<=3:continue
            checked+=1
            prefix=transcript[:3]
            tables,mass,stats=h340_plan(prefix)
            if not tables:continue
            remaining=[list(h) for h in original]
            for _,moves,_ in prefix:
                for seat,rank in moves: remaining[seat].remove(rank)
            for seat,hand in enumerate(remaining):
                own=tuple(sorted(hand))
                self.assertTrue(prior_play_compatible(
                    H340Opening(),own,prefix,seat))
                self.assertIn(own,tables[seat])
                self.assertEqual(dict(transcript[3][1])[seat],tables[seat][own])
        self.assertGreater(checked,0)

    def test_prescribed_sample_guards_and_incorrect_reference_rejected(self):
        for start in STARTS:
            with self.assertRaises(ValueError):
                cohort(start+1,2)
            with self.assertRaises(ValueError):
                cohort(start,GAMES+1)
        with self.assertRaises(ValueError):
            h340_plan(())

if __name__=="__main__":unittest.main()
