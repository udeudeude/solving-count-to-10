"""Deterministic binary deals for cross-language STANDARD six-player studies.

The binary file consists of 30 unsigned bytes per deck in original shuffled
order, generated using Python's Random(seed).shuffle, just as game.deal does.
Seat p receives positions p, p+6, p+12, p+18, p+24. No strategy
receives any opponent's private cards.
"""
from random import Random
import argparse


def write_deals(players, start, count, output):
    if players != 6:
        raise ValueError("codebook search is currently six-player STANDARD only")
    with open(output, "wb") as f:
        for seed in range(start, start + count):
            cards = [v for v in range(1, 11) for _ in range(3)]
            Random(seed).shuffle(cards)
            f.write(bytes(cards))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("players", type=int)
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("output")
    a = parser.parse_args()
    write_deals(a.players, a.start, a.count, a.output)
