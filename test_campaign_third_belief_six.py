"""Independent original-deal skepticism for campaign third-row policy."""
import unittest
from collections import Counter
from random import Random

from campaign_public_belief_preflight import (
    SEEDS, candidates, exact_compatible_count, original_prefix,
)
from campaign_third_belief_six import (
    CAP, GAMES, PASSES, SAMPLES, STARTS, CampaignThirdOpening,
    posterior_worlds, public_seed, shared_third_plan,
)
from exact_belief import prior_play_compatible
from final_round_reservation import advance, independent_replay
from game import deal, play
from standard_champions import champion_standard, pre_h191_standard


class OriginalBeliefAndLegalPolicy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.public,cls.actual,_won=original_prefix(SEEDS[0])
        assert cls.public and len(cls.public)==2

    def test_frozen_no_qualification_seeds_and_rules(self):
        self.assertEqual((CAP,SAMPLES,PASSES,GAMES),(20000,96,2,12))
        self.assertEqual(len(STARTS),2)
        self.assertNotEqual(STARTS[0],STARTS[1])
        self.assertTrue(all(
            seed not in SEEDS for start in STARTS for seed in range(start,start+GAMES)))
        for players,sizes,rounds in (
            (4,(8,8,7,7),7),(5,(6,6,6,6,6),6),
            (6,(5,5,5,5,5,5),5)):
            cards=deal(players,Random(11+players))
            self.assertEqual(tuple(map(len,cards)),sizes)
            self.assertEqual(sum(sizes),30)
            won,h=play(cards,champion_standard(players),Random(21),
                       trace=True,cards_per_turn=1)
            self.assertLessEqual(len(h),rounds)
            self.assertEqual(independent_replay(cards,h)>10,won)

    def test_physical_sampler_matches_independent_exact_weight(self):
        public=self.public
        train,val,mass,states,capped=posterior_worlds(public)
        self.assertFalse(capped)
        self.assertEqual((len(train),len(val)),(SAMPLES,SAMPLES))
        self.assertGreater(mass,0)
        observed=Counter(v for _before,moves,_after in public for _s,v in moves)
        rem=tuple(3-observed[v] for v in range(1,11))
        opening=pre_h191_standard(6)
        opts=tuple(tuple(tri for tri in candidates(rem)
                         if prior_play_compatible(opening,tri,public,s))
                   for s in range(6))
        shown=tuple(Counter(v for _before,moves,_after in public
                            for t,v in moves if t==s) for s in range(6))
        other,other_states,hit=exact_compatible_count(rem,opts,shown,CAP)
        self.assertFalse(hit)
        self.assertEqual(mass,other)
        self.assertLessEqual(states,CAP)
        for world in train+val:
            self.assertEqual(len(world),6)
            self.assertEqual(Counter(x for tri in world for x in tri),
                             Counter({r:rem[r-1] for r in range(1,11) if rem[r-1]}))
            for seat,tri in enumerate(world):
                self.assertTrue(prior_play_compatible(opening,tri,public,seat))
        for seat,tri in enumerate(self.actual):
            self.assertTrue(prior_play_compatible(opening,tri,public,seat))

    def test_common_plan_and_private_action_are_deterministic(self):
        public=self.public
        first,meta=shared_third_plan(public)
        second,meta2=shared_third_plan(tuple(public))
        self.assertEqual(first,second)
        self.assertEqual(meta,meta2)
        self.assertIsInstance(public_seed(public),int)
        target=public[-1][2]
        policy=CampaignThirdOpening()
        for seat,tri in enumerate(self.actual):
            actual=policy(tri,target,public,seat,Random(0))
            self.assertEqual(actual,policy(tuple(reversed(tri)),target,public,
                                           seat,Random(999)))
            self.assertIn(actual,tri)

    def test_actual_deal_after_third_has_original_policy_support(self):
        public=self.public
        cards=deal(6,Random(SEEDS[0]))
        rest=[list(h) for h in cards]
        for _t,moves,_u in public:
            for seat,value in moves:
                rest[seat].remove(value)
        opening=CampaignThirdOpening()
        target=public[-1][2]
        actions=tuple(opening(tuple(rest[s]),target,public,s,Random(9))
                      for s in range(6))
        nxt=advance(target,actions)
        third=(target,tuple(enumerate(actions)),nxt)
        for s,a in enumerate(actions):rest[s].remove(a)
        history=public+(third,)
        for seat in range(6):
            self.assertTrue(prior_play_compatible(
                opening,tuple(rest[seat]),history,seat))
        self.assertEqual(len(rest[0]),2)


if __name__=="__main__":
    unittest.main()
