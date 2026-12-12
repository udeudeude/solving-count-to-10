"""Independent finite-word, physical-hand, and canonical-game H580 audits."""
from collections import Counter
from random import Random
import unittest

from game import deal as canonical_deal, play
from h579_balanced_backbone import deal as oracle_deal, construct as prior_construct
from h580_rank_window_certificate import (
    original_ok, residual_window_load, find_cap3_representatives,
    find_short_blocks, construct, enumerate_words, greedy_min_blocks,
    exhaustive_word_lemma,
)


def independent_minblocks(word):
    """Dynamic programming unrelated to greedy block partitioner."""
    dp=[100]*(len(word)+1);dp[0]=0
    for i in range(1,len(word)+1):
        for j in range(max(0,i-3),i):
            segment=word[j:i]
            if len(set(segment))==len(segment):
                dp[i]=min(dp[i],dp[j]+1)
    return dp[-1]


def skeptical_replay(hands,rows):
    """Independent simultaneous-count and card-conservation implementation."""
    stock=[Counter(h) for h in hands]
    target=1
    for row in rows:
        assert len(row)==len(hands)
        observed=Counter()
        for s,rank in enumerate(row):
            assert stock[s][rank]>0,(s,rank)
            stock[s][rank]-=1
            observed[rank]+=1
        while target<=10 and observed[target]==1:
            target+=1
    assert target==11
    assert [sum(c.values()) for c in stock]==[len(h)-len(rows) for h in hands]


class Skeptic(unittest.TestCase):
    def test_all_138600_target_words_with_independent_dynamic_programming(self):
        assert exhaustive_word_lemma()=={
            4:{4:14272,5:9728,6:1176,7:24},
            5:{4:92640,5:20400,6:360},
        }
        for counts,limit in [((3,3,2,2),7),((2,2,2,2,2),6)]:
            for word in enumerate_words(counts):
                minimal=independent_minblocks(word)
                self.assertEqual(greedy_min_blocks(word),minimal)
                self.assertLessEqual(minimal,limit)
                self.assertIsNotNone(find_short_blocks(word,len(counts)))

    def test_real_original_canonical_full_wins_and_hidden_hand_boundaries(self):
        for n in (4,5):
            success=0
            for seed in range(20580000000,20580000800):
                hands=oracle_deal(n,seed)
                self.assertTrue(original_ok(hands))
                self.assertEqual([list(hand) for hand in hands],
                                 canonical_deal(n,Random(seed)))
                witness=construct(hands)
                if witness is None:continue
                assigned=witness['assigned']
                self.assertLessEqual(residual_window_load(hands,assigned),3)
                rows=witness['rows']
                self.assertEqual(len(rows),11-n)
                skeptical_replay(hands,rows)
                # Explicit full-information test oracle, never a live strategy.
                def cheating_row_replayer(hand,target,history,seat,rng):
                    return rows[len(history)][seat]
                won,history=play(hands,cheating_row_replayer,
                                 Random(0),trace=True,cards_per_turn=1)
                self.assertTrue(won)
                self.assertLessEqual(len(history),11-n)
                success+=1
            self.assertGreater(success,750)

    def test_sufficient_not_necessary_original_examples(self):
        # Two observed genuine seed examples outside the new stronger subset.
        for n,seed in [(4,20580000214),(5,20580000174)]:
            hands=oracle_deal(n,seed)
            self.assertIsNone(find_cap3_representatives(hands))
            self.assertIsNone(construct(hands))
            witness=prior_construct(hands)
            self.assertIsNotNone(witness)
            skeptical_replay(hands,witness['rows'])

    def test_original_456_one_card_round_limits(self):
        for n,sizes in [(4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)]:
            for i in range(120):
                hands=canonical_deal(n,Random(580000+i))
                self.assertEqual(tuple(map(len,hands)),sizes)
                def burn_highest(hand,target,history,seat,rng):
                    return max(hand)
                won,history=play(hands,burn_highest,Random(0),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(len(history),11-n)
                self.assertFalse(won)
                self.assertTrue(all(len(row[1])==n for row in history))


if __name__=='__main__':
    unittest.main()
