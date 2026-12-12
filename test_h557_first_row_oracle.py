"""H557 independent ORIGINAL physical test; oracle is not a playable strategy."""
from collections import Counter
from functools import lru_cache
from itertools import product
from random import Random
import math
import subprocess
import tempfile
from pathlib import Path

EXACT = {
    4: (30324176252160, 31967895960000),
    5: (31881879048000, 31967895960000),
    6: (31963272600000, 31967895960000),
}

def dealer(n, seed):
    cards = [v for v in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(cards)
    return tuple(tuple(cards[s::n]) for s in range(n))

def matching_oracle(hands, k=4):
    """Separate memoized matching implementation, not the H557 C++ routine."""
    n = len(hands)
    eligible = [sum(1 << s for s, hand in enumerate(hands) if r in hand)
                for r in range(1, k + 1)]
    required = sum(1 << s for s, hand in enumerate(hands)
                   if not any(x > k for x in hand))

    @lru_cache(None)
    def visit(rank, used):
        if rank == k:
            return (used & required) == required
        return any(eligible[rank] & (1 << seat) and not used & (1 << seat)
                   and visit(rank + 1, used | (1 << seat))
                   for seat in range(n))
    return visit(0, 0)

def brute_cards(hands, k=4):
    """Directly enumerate all legal simultaneously selected one-card profiles."""
    for plays in product(*(sorted(set(hand)) for hand in hands)):
        counts = Counter(plays)
        if all(counts[r] == 1 for r in range(1, k + 1)):
            return True
    return False

def check():
    cpp = Path(__file__).with_name('h557_exact_first_row_oracle.cpp')
    with tempfile.TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / 'oracle')
        subprocess.run(['g++', '-O2', '-std=c++17', '-Wall', '-Wextra',
                        '-pedantic', str(cpp), '-o', binary], check=True)
        out = subprocess.check_output([binary], text=True)
    lines = out.strip().splitlines()
    assert len(lines) == 12, lines
    for line in lines:
        values = dict(part.split('=') for part in line.split())
        n, k = int(values['n']), int(values['k'])
        x, y = int(values['success']), int(values['total'])
        assert y == math.prod(math.comb(30 - 3*r, 3) for r in range(k))
        if k == 4: assert (x, y) == EXACT[n], (n, x, y)
        assert 0 <= x <= y

    for n in (4, 5, 6):
        for k in (1, 2, 3, 4):
            for index in range(40):
                hands = dealer(n, 20412300000 + 10000*n + index)
                assert sum(map(len, hands)) == 30
                assert Counter(v for h in hands for v in h) == Counter({v:3 for v in range(1,11)})
                assert tuple(map(len,hands)) == ((8,8,7,7) if n==4 else (30//n,)*n)
                assert matching_oracle(hands,k) == brute_cards(hands,k), (n,k,index)
        # Distinct original-deal Monte Carlo validates exact physical combinatorics.
        trials = 20000
        successes = sum(matching_oracle(dealer(n, 20412390000 + n*100000 + i))
                        for i in range(trials))
        expected = EXACT[n][0] / EXACT[n][1]
        sd = math.sqrt(expected*(1-expected)/trials)
        assert abs(successes/trials-expected) < max(0.0005,6*sd), (n,successes,expected)
        print('H557_INDEPENDENT n=',n,'physical=',successes,'/',trials,'exact=',expected)
    print('H557_INDEPENDENT PASS: 12 exact ratios; 480 independent full-action mirrors; 60k physical deals')

if __name__ == '__main__':
    check()
