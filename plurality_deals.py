"""Make identical Python-Random physical decks for independent C++ replay.

Usage: python plurality_deals.py START COUNT DESTINATION.bin
Rows are exactly 30 bytes, cyclically assigned to seats 0..3 by byte offset.
The generator uses the same shuffle convention as game.deal().
"""
from random import Random
import sys

def generate(start, count, path):
    with open(path, "wb") as output:
        for seed in range(start, start + count):
            deck = bytearray(v for v in range(1, 11) for _ in range(3))
            Random(seed).shuffle(deck)
            output.write(deck)

if __name__ == "__main__":
    generate(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
