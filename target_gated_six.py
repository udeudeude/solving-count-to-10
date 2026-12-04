"""Development-selected PUBLIC-target-gated six-player one-card codebook.

Training only: 99100000..99119999 (20k), threshold sweep, tie broken by
fixed enumeration. Development only: 99200000..99219999. Frozen before
998/999 holdouts, never retrain on those hands. Do NOT combine this opening
with Bayesian BookSix posterior machinery: prior action likelihoods differ.
"""
from dataclasses import dataclass
from evolved_codebook import BOOK
from rebalanced_six import REBALANCED_BOOK
from opening_rebalance_parity import CandidateBook

_SECOND_ONLY = CandidateBook(
    (BOOK[0], REBALANCED_BOOK[1], BOOK[2], BOOK[3], BOOK[4]))
_LOW_TARGET_THIRD = CandidateBook(
    (BOOK[0], REBALANCED_BOOK[1], REBALANCED_BOOK[2], BOOK[3], BOOK[4]))

@dataclass(frozen=True)
class TargetGatedSix:
    def __call__(self, hand, target, history, player, rng):
        # Everyone knows the round and public target; the choice of book is
        # identical for every seat and does not inspect anyone else's cards.
        book = (_LOW_TARGET_THIRD if len(history) == 2 and target <= 5
                else _SECOND_ONLY)
        return book(hand, target, history, player, rng)
