"""Independent legal-game and cross-language verification of TargetGatedSix."""
from pathlib import Path
from tempfile import TemporaryDirectory
from random import Random
import subprocess

from evolved_codebook import BOOK, BookSix
from rebalanced_six import REBALANCED_BOOK, RebalancedSix
from opening_rebalance_parity import CandidateBook
from target_gated_six import TargetGatedSix
from final_round_reservation import independent_replay
from game import deal, play


def verify(start=100300000, count=180):
    second = CandidateBook((BOOK[0], REBALANCED_BOOK[1], *BOOK[2:]))
    strategies=(BookSix(),RebalancedSix(),second,TargetGatedSix())
    py=[0]*len(strategies)
    with TemporaryDirectory() as tmp:
        deckfile=Path(tmp)/"deals.bin"
        with deckfile.open("wb") as out:
            for seed in range(start,start+count):
                deck=[v for v in range(1,11) for _ in range(3)]
                Random(seed).shuffle(deck)
                out.write(bytes(deck))
                hands=[deck[p::6] for p in range(6)]
                assert hands==deal(6,Random(seed))
                traces=[]
                for j,s in enumerate(strategies):
                    win,hist=play(hands,s,trace=True,cards_per_turn=1)
                    py[j]+=win
                    assert (independent_replay(hands,hist)>10)==win
                    assert all(len(moves)==6 for _,moves,_ in hist)
                    traces.append(hist)
                # No first-round change and every book has a fixed public
                # row selection for each player's private hand.
                assert traces[0][:1]==traces[2][:1]==traces[3][:1]
                assert traces[2][:2]==traces[3][:2]
        program=Path(tmp)/"target_gated_study"
        source=Path(__file__).with_name("target_gated_study.cpp")
        subprocess.run(["c++","-O3","-std=c++17",str(source),"-o",
                        str(program)],check=True)
        lines=subprocess.run([str(program),"confirm",str(deckfile),str(start)],
                             check=True,capture_output=True,text=True).stdout
    cpp=[int(line.split()[3]) for line in lines.splitlines()
         if line.startswith("POLICY ")]
    assert cpp==py, (cpp,py)
    print("PASS public-gated legal one-card canonical Python/C++ parity",
          count, "independent deals", py,flush=True)


if __name__=="__main__":
    verify()
