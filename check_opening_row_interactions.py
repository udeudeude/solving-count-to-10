"""Independent canonical Python audit of all eight six-player row masks.

The accelerated C++ simulator and this audit use different implementations
of deals, card removal, and public transcripts. Masks are FIXED 2x2x2 row
combinations, not data-trained variants. No oracle actions are legal play.
"""
from collections import Counter
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
import subprocess

from evolved_codebook import BOOK
from rebalanced_six import REBALANCED_BOOK
from opening_rebalance_parity import CandidateBook
from game import deal, play
from final_round_reservation import independent_replay


def masked_book(mask):
    return CandidateBook(tuple(
        REBALANCED_BOOK[r] if r < 3 and mask & (1 << r) else BOOK[r]
        for r in range(5)
    ))


def verify(samples=160, seed_base=99700000):
    assert all(a == b for a, b in zip(BOOK[3:], REBALANCED_BOOK[3:]))
    wins = [0] * 8
    with TemporaryDirectory() as temp:
        binary_deals = Path(temp) / "deals.bin"
        with binary_deals.open("wb") as out:
            for seed in range(seed_base, seed_base + samples):
                deck = [v for v in range(1, 11) for _ in range(3)]
                Random(seed).shuffle(deck)
                out.write(bytes(deck))
                hands = [deck[p::6] for p in range(6)]
                assert hands == deal(6, Random(seed))
                for mask in range(8):
                    won, history = play(hands, masked_book(mask), trace=True,
                                        cards_per_turn=1)
                    assert all(len(moves) == 6 for _, moves, _ in history)
                    assert (independent_replay(hands, history) > 10) == won
                    wins[mask] += int(won)
        source = Path(__file__).with_name("opening_row_interactions.cpp")
        binary = Path(temp) / "opening_rows"
        subprocess.run(["c++", "-O3", "-std=c++17", str(source), "-o",
                        str(binary)], check=True)
        result = subprocess.run([str(binary), str(binary_deals)], check=True,
                                capture_output=True, text=True)
        cpp_wins = {}
        for line in result.stdout.splitlines():
            fields = line.split()
            if fields[:1] == ["MASK"]:
                cpp_wins[int(fields[1])] = int(fields[3])
        assert cpp_wins == dict(enumerate(wins)), (cpp_wins, wins)
    print("PASS independent Python/C++ one-card parity", samples,
          "seeds", seed_base, "all eight masks", wins, flush=True)


if __name__ == "__main__":
    verify()
