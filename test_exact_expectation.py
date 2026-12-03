"""Independent audits of exact six-player fourth-round expectation."""
from collections import Counter
from math import comb
from random import Random
import unittest

from game import deal, play
from bayesian_endgame import champion, advance
from exact_belief import ExactPublicPosterior
from exact_expectation import (
    ExactExpectationDecision, exact_action_scores, win_from_fourth,
)
from final_round_reservation import independent_replay


def fourth_state(seed):
    hands = deal(6, Random(seed))
    won, history = play(hands, champion(), Random(seed + 10000000), trace=True)
    if len(history) < 4:
        return None
    left = [list(h) for h in hands]
    for _, moves, _ in history[:3]:
        for p, v in moves:
            left[p].remove(v)
    return hands, tuple(history[:3]), left


def brute_force(base, hand, target, history, player):
    """Independent recursion over physical-copy combinations: no DP from policy."""
    posterior = ExactPublicPosterior(base, hand, history, player)
    supply = Counter(posterior.pool)
    before = Counter(v for _, moves, _ in history for _, v in moves)
    survivors = Counter({v: 3 - before[v] for v in range(1,11)})
    result = Counter()
    actions = tuple(hand)

    def rec(i, pending, selections, weight):
        if i == len(posterior.others):
            assert not +pending
            for act in actions:
                current = advance(target, [act]+list(selections))
                if current <= 10:
                    fourth_counts = Counter([act]+list(selections))
                    forced = []
                    for value, count in survivors.items():
                        forced.extend([value]*(count - fourth_counts[value]))
                    current = advance(current, forced)
                result[act] += weight * int(current > 10)
            result["total"] += weight
            return
        p = posterior.others[i]
        for v,w in posterior.options[i]:
            if pending[v] < (2 if v == w else 1) or pending[w] < 1:
                continue
            ways = comb(pending[v], 2) if v == w else pending[v]*pending[w]
            next_pending = pending.copy()
            next_pending[v] -= 1
            next_pending[w] -= 1
            move = base((v,w), target, history, p, Random(0))
            rec(i + 1, next_pending, selections + (move,), weight * ways)

    rec(0, supply, (), 1)
    return result[actions[0]], result[actions[1]], result["total"]


class ExpectationTests(unittest.TestCase):
    def test_last_round_by_conservation_matches_direct_replay(self):
        for seed in range(12):
            state = fourth_state(80400000 + seed)
            if state is None:
                continue
            hands, hist, remaining = state
            t = hist[-1][2]
            cards = [v for h in remaining for v in h]
            survivor = [Counter(cards)[v] for v in range(1,11)]
            fourth = [h[seed % 2] for h in remaining]
            c = Counter(fourth)
            count_vec = [c[v] for v in range(1,11)]
            last = []
            for h, a in zip(remaining, fourth):
                last.append(h[0] if h[1] == a else h[1])
            direct = advance(advance(t, fourth), last) > 10
            self.assertEqual(win_from_fourth(t, count_vec, survivor), direct)

    def test_exact_aggregation_agrees_with_separate_exhaustive_enumerator(self):
        checked = 0
        for seed in range(80500000, 80500100):
            state = fourth_state(seed)
            if state is None:
                continue
            _, hist, left = state
            player = (hist[-1][2] - 1)%6
            hand = left[player]
            if hand[0] == hand[1]:
                continue
            post = ExactPublicPosterior(champion(), hand, hist, player)
            if post.total > 4000:
                continue
            exact = exact_action_scores(champion(), hand, hist[-1][2], hist, player)
            brute = brute_force(champion(), hand, hist[-1][2], hist, player)
            self.assertEqual(exact, brute)
            checked += 1
            if checked >= 3:
                break
        self.assertGreaterEqual(checked, 2, "must find nontrivial audited states")

    def test_exact_zero_margin_conditional_dominance(self):
        """Sampled states cannot reverse exact posterior expectation ordering."""
        base = champion()
        pure = ExactExpectationDecision(base, "target", 0.0)
        guard = ExactExpectationDecision(base, "target", 0.05)
        checked = 0
        for seed in range(80700000, 80700035):
            state = fourth_state(seed)
            if state is None:
                continue
            _, hist, remaining = state
            t = hist[-1][2]
            player = (t-1)%6
            hand = remaining[player]
            if hand[0] == hand[1]:
                continue
            wins_a, wins_b, total = exact_action_scores(
                base, hand, t, hist, player)
            scores = {hand[0]:wins_a, hand[1]:wins_b}
            regular = base(hand,t,hist,player,Random(1))
            safe = guard(hand,t,hist,player,Random(1))
            optimum = pure(hand,t,hist,player,Random(1))
            self.assertGreaterEqual(scores[optimum],scores[safe])
            self.assertGreaterEqual(scores[safe],scores[regular])
            checked += 1
            if checked == 12:
                break
        self.assertEqual(checked,12)

    def test_policy_legal_and_publicly_replayable(self):
        policy = ExactExpectationDecision(champion(), "target")
        for seed in range(80600000,80600006):
            hands = deal(6,Random(seed))
            won, trace = play(hands,policy,Random(seed+10000000),trace=True)
            self.assertEqual(independent_replay(hands,trace) > 10,won)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))

    def test_policy_identical_to_baseline_for_first_three_rounds(self):
        base=champion()
        policy=ExactExpectationDecision(base,"target")
        for seed in range(80600020,80600025):
            hands=deal(6,Random(seed))
            _,hist=play(hands,base,trace=True)
            partial=[list(h) for h in hands]
            for r, (before, moves, after) in enumerate(hist[:3]):
                for player in range(6):
                    self.assertEqual(policy(tuple(partial[player]),before,
                                            hist[:r],player,Random(1)),
                                     base(tuple(partial[player]),before,
                                          hist[:r],player,Random(1)))
                for p,v in moves:
                    partial[p].remove(v)


if __name__ == "__main__":
    unittest.main()
