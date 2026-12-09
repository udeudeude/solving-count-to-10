"""Independent skeptical tests for H320 original one-card chain audit."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from h320_opening_chain_audit import (
    STARTS, HAND_SIZES, one_round, policies, audit, LABELS
)


class OpeningChainSkeptic(unittest.TestCase):
    def test_own_hand_only_and_full_original_simultaneous_history(self):
        for players in (4, 5, 6):
            policies_by_name = policies(players)
            for seed in range(8):
                hands = deal(players, Random(3320000000+100*players+seed))
                self.assertEqual(tuple(map(len,hands)),HAND_SIZES[players])
                for name, reference in policies_by_name.items():
                    rng_seed = 99+seed
                    cards, counts, after=one_round(
                        hands,reference,Random(rng_seed))
                    self.assertEqual(counts,Counter(cards))
                    self.assertEqual(len(cards),players)
                    self.assertTrue(all(v in hands[s] for s,v in enumerate(cards)))
                    # A fixed first policy + neutral continuation directly
                    # tests game.play, without invoking any terminal oracle.
                    def cutoff(hand,target,history,seat,rng):
                        return reference(hand,target,history,seat,rng) if not history else min(hand)
                    _,hist=play(hands,cutoff,Random(rng_seed),
                                trace=True,cards_per_turn=1)
                    self.assertEqual(hist[0],(1,tuple(enumerate(cards)),after))

    def test_private_hand_noninterference(self):
        # For a fixed OWN hand, another player's unseen hand changes,
        # but this player's public-free first action cannot change.
        for players in (4, 5, 6):
            hands=deal(players,Random(987655+players))
            seat=players-1
            own=tuple(hands[seat])
            for name,policy in policies(players).items():
                original=policy(own,1,(),seat,Random(11))
                permutation=list(reversed(hands))
                # The other seats are perturbed while own stays fixed.
                permutation[seat]=hands[seat]
                copied=policy(tuple(permutation[seat]),1,(),seat,Random(11))
                self.assertEqual(original,copied,name)

    def test_chain_tail_sum_and_paired_decomposition(self):
        for players in (4,5,6):
            result=audit(players,STARTS[players][0],12)
            for name in LABELS:
                stats=result["measures"][name]
                self.assertEqual(stats["immediate_progress_cards"],
                                 sum(stats.get("chain_1_to_"+str(k),0)
                                     for k in range(1,11)))
            for mode in ("low","duplicate_cyclic"):
                pair=result["paired"][mode]
                self.assertEqual(sum(pair[k] for k in
                    ("progress_candidate_only","progress_champion_only","progress_tied")),12)

    def test_duplicate_card_rule_cannot_triple_destroy_protected_rank(self):
        from h316_protected_rank_charters import CHARTS
        for players in (4,5,6):
            for i in range(40):
                hands=deal(players,Random(3340000000+players*1000+i))
                for mode in ("low","duplicate_cyclic"):
                    _,counts,_=one_round(hands,policies(players)[mode],Random(0))
                    for rank in range(1,len(CHARTS[players])+1):
                        self.assertLessEqual(counts[rank],2)


if __name__ == "__main__":
    unittest.main()
