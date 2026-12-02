"""Early comparison: static, stalled-round, and claimant ownership protocols."""
from game import (two_lowest, two_modulo, two_rotating_modulo,
                  two_claim_target, two_historical_claim)
from experiments import compare

if __name__ == '__main__':
    compare(policies=[two_lowest, two_modulo, two_rotating_modulo,
                      two_claim_target, two_historical_claim],
            n=20000, seed=20400000, players=3, cards_per_turn=2)
