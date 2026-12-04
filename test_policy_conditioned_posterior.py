"""Independent mathematical, physical-hand and privacy audits for modified posterior."""
from collections import Counter
from itertools import combinations
from random import Random
import unittest

from game import deal, play, lowest_useful, highest
from exact_belief import prior_play_compatible
from final_round_reservation import advance, independent_replay
from policy_conditioned_posterior import (
    PolicyConditionedPosterior, ConditionedFifth, actual_shield)
from fifth_five import fifth_seat


def penultimate(seed, players, policy):
    hands = deal(players, Random(seed))
    win, hist = play(hands, policy, Random(seed + 10_000_000),
                     trace=True, cards_per_turn=1)
    cut = 4 if players == 5 else 3
    if len(hist) <= cut or hist[cut-1][2] > 10:
        return None
    prior = hist[:cut]
    left = [list(h) for h in hands]
    for _, moves, _ in prior:
        for p, v in moves:
            left[p].remove(v)
    assert all(len(h) == 2 for h in left)
    return hands, left, prior


def literal_brute(players, policy, me, hand, history, counts):
    """Independent labeled-card enumeration, never the posterior's recursion."""
    others = tuple(p for p in range(players) if p != me)
    pool = tuple(v for v in range(1, 11) for _ in range(counts[v-1]))
    assert len(pool) == 2*(players-1)
    total = [0,0,0]
    target = history[-1][2]
    hands = {me:tuple(hand)}
    def visit(i, positions):
        if i == len(others):
            assert not positions
            for j, value in enumerate(hand):
                plays = []
                last = []
                for p in range(players):
                    pair = hands[p]
                    action = value if p == me else policy(
                        pair, target, history, p, Random(0))
                    plays.append(action)
                    other = list(pair)
                    other.remove(action)
                    last.append(other[0])
                after = advance(target, plays)
                won = after > 10 or advance(after, last) > 10
                total[j] += int(won)
            total[2] += 1
            return
        p = others[i]
        for take in combinations(positions, 2):
            pair = tuple(sorted(pool[x] for x in take))
            if not prior_play_compatible(policy, pair, history, p):
                continue
            hands[p] = pair
            visit(i+1, tuple(x for x in positions if x not in take))
    visit(0, tuple(range(len(pool))))
    return tuple(total)


class ModifiedPosteriorTests(unittest.TestCase):
    def test_exact_five_matches_independently_labeled_physical_enumeration(self):
        example = next(penultimate(seed, 5, lowest_useful)
                       for seed in range(900100000, 900100200)
                       if penultimate(seed, 5, lowest_useful) is not None)
        hands, left, history = example
        me = 1
        pair = tuple(left[me])
        post = PolicyConditionedPosterior(5, lowest_useful, pair, history, me)
        self.assertTrue(post.supports(left))
        independent = literal_brute(5, lowest_useful, me, pair, history,
                                    post.counts)
        self.assertEqual(post.scores(), independent)
        self.assertGreater(post.total, 0)

    def test_true_policy_likelihood_never_excludes_the_real_hand(self):
        for players, seeds in ((5, range(900200000,900200010)),
                               (6, range(900300000,900300005))):
            policy = actual_shield(players)
            checked = 0
            for seed in seeds:
                episode = penultimate(seed, players, policy)
                if episode is None:
                    continue
                initial, left, history = episode
                self.assertEqual(independent_replay(initial,
                    play(initial,policy,trace=True,cards_per_turn=1)[1]) > 10,
                    play(initial,policy,cards_per_turn=1))
                p = (fifth_seat(history[-1][2]) if players == 5
                     else (history[-1][2] - 1) % 6)
                post = PolicyConditionedPosterior(players, policy,
                                      tuple(left[p]), history, p)
                self.assertTrue(post.supports(left), (players, seed))
                self.assertGreater(post.total, 0)
                checked += 1
            self.assertGreater(checked, 0)

    def test_wrong_protocol_invalidates_real_world_probability(self):
        example = next(penultimate(seed,5,highest)
                       for seed in range(900400000,900400100)
                       if penultimate(seed,5,highest) is not None)
        _, left, history = example
        owner = 0
        good = PolicyConditionedPosterior(5,highest,left[owner],history,owner)
        self.assertTrue(good.supports(left))
        self.assertTrue(any(not prior_play_compatible(lowest_useful,
                        tuple(left[p]),history,p) for p in range(5)))

    def test_conditioned_decision_is_legal_and_improves_its_own_exact_score(self):
        base = actual_shield(5)
        chooser = ConditionedFifth(base)
        checked = 0
        for seed in range(900500000,900500024):
            episode = penultimate(seed,5,base)
            if episode is None:
                continue
            _, left, history = episode
            t = history[-1][2]
            p = fifth_seat(t)
            hand = tuple(left[p])
            if hand[0] == hand[1]:
                continue
            if any(sum(v==k for _,moves,_ in history for _,v in moves)==3
                   for k in range(t,11)):
                continue
            old = base(hand,t,history,p,Random(0))
            new = chooser(hand,t,history,p,Random(0))
            post = PolicyConditionedPosterior(5,base,hand,history,p)
            a,b,_=post.scores()
            scores={hand[0]:a,hand[1]:b}
            self.assertIn(new,hand)
            self.assertGreaterEqual(scores[new],scores[old])
            checked += 1
            if checked >= 3:
                break
        self.assertGreater(checked,0)


if __name__ == "__main__":
    unittest.main()
