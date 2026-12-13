"""Campaign correction: independently enumerate H580's finite word lemma.

H586 (December 12) ALREADY proves every original FOUR/FIVE deal has a
perfect-information winning schedule. This checks its critical finite word
ingredient independently of h580_rank_window_certificate.py. It does not
produce a new theorem or a legal hidden-hand policy.

Run: python campaign_h586_prior_art_audit.py
"""
from collections import Counter


def unique_words(quotas):
    remaining = list(quotas)
    prefix = []
    def build():
        if len(prefix) == sum(quotas):
            yield tuple(prefix)
            return
        for seat in range(len(quotas)):
            if remaining[seat]:
                remaining[seat] -= 1
                prefix.append(seat)
                yield from build()
                prefix.pop()
                remaining[seat] += 1
    yield from build()


def greedy_blocks(word):
    blocks = []
    for seat in word:
        if not blocks or len(blocks[-1]) >= 3 or seat in blocks[-1]:
            blocks.append([])
        blocks[-1].append(seat)
    return len(blocks)


def independent_min_blocks(word):
    """Independent shortest-path computation, not the greedy construction."""
    dp = [0] + [100] * len(word)
    for i in range(len(word)):
        for j in range(i + 1, min(i + 3, len(word)) + 1):
            if len(set(word[i:j])) == j - i:
                dp[j] = min(dp[j], dp[i] + 1)
    return dp[-1]


def run():
    expected = {
        (3, 3, 2, 2): {4: 14272, 5: 9728, 6: 1176, 7: 24},
        (2, 2, 2, 2, 2): {4: 92640, 5: 20400, 6: 360},
    }
    for quotas, distribution in expected.items():
        counts = Counter()
        for word in unique_words(quotas):
            g = greedy_blocks(word)
            assert independent_min_blocks(word) == g, word
            counts[g] += 1
        assert dict(counts) == distribution, (quotas, counts)
        assert sum(counts.values()) == (25200 if len(quotas) == 4 else 113400)
        assert max(counts) <= 11 - len(quotas)
        print("H586_PRIOR_PROOF_AUDIT", quotas, dict(sorted(counts.items())))
    print("PASS: all 138600 owner words; H586 is PRE-EXISTING work")


if __name__ == "__main__":
    run()
