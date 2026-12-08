"""Independent H275 own-hand/posterior/safety skeptics."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h262_public_ten_mutex import H262CoherentFour,H262Opening,EARLY
from h275_antipodal_four import (H275CoherentFour,H275Opening,
                                h275_trigger,h275_plan)
from standard_champions import champion_standard

class H275Skeptical(unittest.TestCase):
    def test_unchanged_pre_cut_and_unchanged_protected_ten(self):
        for seed in range(1963400000,1963400080):
            hands=deal(4,Random(seed))
            a,ctl=play(hands,H262CoherentFour(),Random(seed+10000000),
                       cards_per_turn=1,trace=True)
            b,chg=play(hands,H275CoherentFour(),Random(seed+10000000),
                       cards_per_turn=1,trace=True)
            self.assertEqual(ctl[:EARLY],chg[:EARLY])
            self.assertEqual((independent_replay(hands,ctl)>10),a)
            self.assertEqual((independent_replay(hands,chg)>10),b)
            if len(ctl)>EARLY and len(chg)>EARLY and ctl[EARLY][0]==10:
                self.assertEqual(ctl[:EARLY+1],chg[:EARLY+1])

    def test_original_conditioned_support_at_changed_cut(self):
        matched=0
        for seed in range(1963500000,1963500070):
            hands=deal(4,Random(seed))
            won,trace=play(hands,H275CoherentFour(),Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            self.assertEqual((independent_replay(hands,trace)>10),won)
            if len(trace)<=EARLY+1 or not h275_trigger(trace[EARLY][0],trace[:EARLY]):
                continue
            matched+=1
            tables,_=h275_plan(tuple(trace[:EARLY+1]))
            remain=[list(hand) for hand in hands]
            for _,moves,_ in trace[:EARLY+1]:
                for s,v in moves:remain[s].remove(v)
            for s in (0,1):
                self.assertIn(tuple(sorted(remain[s])),tables[s])
        self.assertGreater(matched,0)

    def test_deterministic_own_cards_and_one_card(self):
        from h273_public_pair_risk_census import public_pairs
        for seed in range(1963600000,1963600050):
            hands=deal(4,Random(seed))
            _,trace=play(hands,champion_standard(4),Random(seed+10000000),
                         trace=True,cards_per_turn=1)
            if len(trace)<=EARLY:continue
            target=trace[EARLY][0]
            prior=trace[:EARLY]
            if not h275_trigger(target,prior):continue
            owners=public_pairs(4,target,prior)["antipodal"]
            self.assertEqual((owners[1]-owners[0])%4,2)
            rest=[list(x) for x in hands]
            for _,moves,_ in prior:
                for s,v in moves:rest[s].remove(v)
            for s,hand in enumerate(rest):
                action=H275Opening()(hand,target,prior,s,Random(seed))
                self.assertIn(action,hand)
                self.assertEqual(action,H275Opening()(hand,target,prior,s,Random(seed+1)))

if __name__=="__main__":unittest.main()
