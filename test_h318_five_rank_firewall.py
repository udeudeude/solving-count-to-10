"""Independent H318 FIVE original one-card firewall and policy-conditioned posterior skepticism."""
import unittest
from collections import Counter
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from final_round_reservation import independent_replay
from game import deal, play
from h316_protected_rank_charters import charter_action, CHARTS
from h318_five_rank_firewall import (
    MODES, STARTS, CAP, GAMES, H318Opening, H318CoherentFive,
    h318_five_plan, paired_p, cohort,
)


class H318FiveSkepticalTests(unittest.TestCase):
    def test_frozen_contract_and_opening_pointwise(self):
        self.assertEqual(MODES, ("duplicate_cyclic", "low"))
        self.assertEqual(STARTS, (3101150500, 3102150500))
        self.assertEqual((GAMES,CAP), (300,5000))
        self.assertEqual(len(CHARTS[5]),8)
        self.assertEqual(paired_p(3,0),0.25)
        for typ in (H318Opening,H318CoherentFive):
            with self.assertRaises(ValueError): typ("unregistered")
        for seed in range(3100150000,3100150100):
            hands=deal(5,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(6,)*5)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({r:3 for r in range(1,11)}))
            for mode in MODES:
                choices=[]
                for seat,hand in enumerate(hands):
                    got=H318Opening(mode)(tuple(hand),1,(),seat,Random(0))
                    self.assertEqual(got,charter_action(hand,seat,5,mode))
                    self.assertIn(got,hand)
                    if 1 <= got <= 8:
                        self.assertTrue(hand.count(got)>=2 or
                                        seat in CHARTS[5][got-1])
                    choices.append(got)
                self.assertTrue(all(Counter(choices)[r]<=2 for r in range(1,9)))

    def test_original_five_history_and_independent_real_private_support(self):
        for mode in MODES:
            seen=0
            for j in range(12):
                seed=3100150500+j
                hands=deal(5,Random(seed))
                weak,wh=play(hands,H318Opening(mode),Random(seed+10000000),
                             trace=True,cards_per_turn=1)
                won,hist=play(hands,H318CoherentFive(mode),
                               Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                self.assertEqual(hist[:4],wh[:4])
                self.assertEqual(independent_replay(hands,hist)>10,won)
                self.assertEqual(independent_replay(hands,wh)>10,weak)
                self.assertTrue(all(tuple(s for s,_ in moves)==tuple(range(5))
                                    for _,moves,_ in hist))
                if len(hist)<5: continue
                seen+=1
                public=hist[:4]
                tables,mass,info=h318_five_plan(public,mode)
                if not tables:
                    self.assertIn(info[3],("capped_fallback",
                                           "physically_unwinnable"))
                    continue
                self.assertTrue(0<=info[1]<=info[2]<=mass)
                remaining=[list(h) for h in hands]
                for _,moves,_ in public:
                    for s,v in moves: remaining[s].remove(v)
                for s,h in enumerate(remaining):
                    own=tuple(sorted(h))
                    self.assertEqual(len(own),2)
                    self.assertTrue(prior_play_compatible(
                        H318Opening(mode),own,public,s))
                    self.assertIn(own,tables[s])
                    self.assertIn(tables[s][own],own)
            self.assertGreater(seen,0)

    def test_manual_hypothetical_initial_hand_replay(self):
        for mode in MODES:
            for seed in (3100150619,3100150620):
                hands=deal(5,Random(seed))
                _,hist=play(hands,H318Opening(mode),Random(seed+10000000),
                            trace=True,cards_per_turn=1)
                if len(hist)<5:continue
                public=hist[:4]
                spent=Counter(v for _,moves,_ in public for _,v in moves)
                residual=[v for v in range(1,11) for _ in range(3-spent[v])]
                for seat in range(5):
                    observed=[dict(moves)[seat] for _,moves,_ in public]
                    for pair in candidate_pairs(residual):
                        own=list(pair)+observed
                        manual=True
                        for turn,(target,_,_) in enumerate(public):
                            got=H318Opening(mode)(
                                tuple(own),target,public[:turn],seat,Random(0))
                            if got!=observed[turn]:
                                manual=False
                                break
                            own.remove(got)
                        self.assertEqual(
                            manual,prior_play_compatible(
                                H318Opening(mode),pair,public,seat),
                            (seed,mode,seat,pair))

    def test_minimal_original_cohort_witness_and_audit(self):
        for mode in MODES:
            x=cohort(STARTS[0],mode,3,audit=3)
            self.assertEqual(x["counts"]["opening_protected_rank_triples"],0)
            self.assertTrue(x["independent_original_physical_replay"])
            self.assertFalse(x["untouched_holdouts_used"])
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+3,MODES[0],3,audit=3)


if __name__=="__main__":
    unittest.main()
