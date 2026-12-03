"""FROZEN post-development simple six-player opening candidate.

This is a candidate, NOT a champion. Selected by the exact predeclared
opening_rebalance.cpp search (search seed 919, 1500 iterations) using only
98300000..98311999 TRAINING and 98400000..98411999 DEVELOPMENT hands.
Holdout seeds 98500000 and 98600000 were reserved afterwards before any
result was inspected. Five-round ownership table remains fully public.

WARNING: Existing BestValueFourthSix and every other BookSix-conditioned
Bayesian policy CANNOT be combined with this modified opening unless their
prior-action likelihoods are recomputed for this new first-three-round book.
"""
from opening_rebalance_parity import CandidateBook
from evolved_codebook import BOOK

REBALANCED_BOOK = (
    (0,4,2,5,1,5,5,5,2,3),
    (0,2,5,1,3,2,1,5,3,4),
    (5,1,1,4,2,1,0,3,4,5),
    (0,2,3,2,1,3,3,4,5,2),
    (5,4,1,2,1,3,1,2,5,2),
)
assert REBALANCED_BOOK[3:] == BOOK[3:]
assert REBALANCED_BOOK[:3] != BOOK[:3]


class RebalancedSix(CandidateBook):
    def __init__(self):
        super().__init__(REBALANCED_BOOK)
