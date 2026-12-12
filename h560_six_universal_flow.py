"""H560: constructive, full-information five-round victory for every six-player deal.

This is an offline *oracle*, never a legal private-information strategy.
At each stage an integral circulation simultaneously balances player, rank,
and adjacent-rank-pair counts. See H560_SIX_PLAYER_UNIVERSAL_THEOREM.md.
"""
from collections import Counter
from random import Random


class Dinic:
    def __init__(self, n):
        self.graph = [[] for _ in range(n)]

    def add(self, u, v, capacity):
        fwd = [v, int(capacity), len(self.graph[v])]
        rev = [u, 0, len(self.graph[u])]
        self.graph[u].append(fwd)
        self.graph[v].append(rev)
        return fwd

    def maxflow(self, start, goal):
        flow = 0
        while True:
            level = [-1] * len(self.graph)
            level[start] = 0
            queue = [start]
            for u in queue:
                for v, capacity, _ in self.graph[u]:
                    if capacity and level[v] < 0:
                        level[v] = level[u] + 1
                        queue.append(v)
            if level[goal] < 0:
                return flow
            pointer = [0] * len(self.graph)

            def send(u, amount):
                if u == goal:
                    return amount
                while pointer[u] < len(self.graph[u]):
                    arc = self.graph[u][pointer[u]]
                    v, capacity, reverse = arc
                    if capacity and level[v] == level[u] + 1:
                        sent = send(v, min(amount, capacity))
                        if sent:
                            arc[1] -= sent
                            self.graph[v][reverse][1] += sent
                            return sent
                    pointer[u] += 1
                return 0

            while True:
                sent = send(start, 1000)
                if not sent:
                    break
                flow += sent


def fair_row(counts, rounds_remaining):
    """Find an integral 6-card row meeting the nested balanced quotas."""
    t = rounds_remaining
    assert len(counts) == 6 and t >= 1
    # 0 = original source; 1..6 = seats; 7..16 = ranks;
    # 17..21 = adjacent rank pairs; 22 = original sink;
    # 23..24 = lower-bound circulation supernodes.
    original_source, original_sink = 0, 22
    super_source, super_sink = 23, 24
    network = Dinic(25)
    demands = [0] * 23
    choices = {}

    def add(u, v, lower, upper, key=None):
        assert 0 <= lower <= upper
        edge = network.add(u, v, upper - lower)
        demands[u] -= lower
        demands[v] += lower
        if key is not None:
            choices[key] = (edge, upper - lower, lower)

    for player, hand in enumerate(counts):
        assert sum(hand.values()) == t
        add(original_source, player + 1, 1, 1)
        for rank in range(1, 11):
            if hand[rank]:
                add(player + 1, rank + 6, 0, 1, (player, rank))

    for rank in range(1, 11):
        total = sum(h[rank] for h in counts)
        assert total <= t
        add(rank + 6, 17 + (rank - 1) // 2,
            total // t, (total + t - 1) // t)

    for group in range(5):
        a, b = 2 * group + 1, 2 * group + 2
        total = sum(h[a] + h[b] for h in counts)
        assert t <= total <= 2 * t
        add(17 + group, original_sink,
            total // t, (total + t - 1) // t)

    add(original_sink, original_source, 6, 6)
    required = 0
    for node, demand in enumerate(demands):
        if demand > 0:
            network.add(super_source, node, demand)
            required += demand
        elif demand < 0:
            network.add(node, super_sink, -demand)
    assert network.maxflow(super_source, super_sink) == required

    result = []
    for player in range(6):
        played = []
        for rank in range(1, 11):
            record = choices.get((player, rank))
            if record:
                arc, capacity, lower = record
                used = lower + capacity - arc[1]
                played.extend([rank] * used)
        assert len(played) == 1
        result.append(played[0])

    for rank in range(1, 11):
        assert result.count(rank) <= 1
    for group in range(5):
        assert 1 <= sum(x in (2 * group + 1, 2 * group + 2)
                        for x in result) <= 2
    return result


def open_hands_winning_schedule(hands):
    """Return a winning schedule (five rounds of six cards) for ANY legal deal."""
    assert len(hands) == 6 and all(len(hand) == 5 for hand in hands)
    assert Counter(x for hand in hands for x in hand) == Counter(
        {rank: 3 for rank in range(1, 11)})
    remaining = [Counter(hand) for hand in hands]
    preliminary = []
    for t in range(5, 0, -1):
        row = fair_row(remaining, t)
        preliminary.append(row)
        for player, rank in enumerate(row):
            remaining[player][rank] -= 1
    assert all(not +hand for hand in remaining)

    ordered = []
    for group in range(5):
        pair = {2 * group + 1, 2 * group + 2}
        rows = [row for row in preliminary if sum(x in pair for x in row) == 2]
        assert len(rows) == 1
        assert set(x for x in rows[0] if x in pair) == pair
        ordered.append(rows[0])
    assert len(set(map(tuple, ordered))) == 5

    target = 1
    for row in ordered:
        counts = Counter(row)
        while target <= 10 and counts[target] == 1:
            target += 1
    assert target == 11
    return ordered


def original_deal(seed):
    cards = [rank for rank in range(1, 11) for _ in range(3)]
    Random(seed).shuffle(cards)
    return [cards[player::6] for player in range(6)]


if __name__ == "__main__":
    import sys
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    offset = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    for i in range(n):
        open_hands_winning_schedule(original_deal(20601211000 + offset + i))
    print("PASS:", n, "six-player deals; all win under omniscient planning")
