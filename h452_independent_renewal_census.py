"""H452 independent original 30-card renewal census, no imported game engine.

An intentionally separate physical reimplementation of RANDOM no-talk
STANDARD plays, testing the H451 exact bank renewal on every row. This is
not a competitive strategy and supplies no champion win claims.
"""
from collections import Counter
from random import Random
import json


def independent_census(players, games=10000):
    if players not in (4,5,6) or games<1:
        raise ValueError("one-card FOUR/FIVE/SIX only")
    rng=Random(45120710+players)
    wins=rounds=progress=harvest=spent=growth=first_progress=first_harvest=0
    for game in range(games):
        deck=[rank for rank in range(1,11) for _ in range(3)]
        rng.shuffle(deck)
        hands=[deck[i::players] for i in range(players)]
        expected=(8,8,7,7) if players==4 else (30//players,)*players
        assert tuple(map(len,hands))==expected
        assert Counter(deck)==Counter({v:3 for v in range(1,11)})
        counts=Counter()
        target=1
        limit=min(map(len,hands)) if players==4 else 30//players
        for step in range(limit):
            if target>10:
                break
            before=target
            choices=[]
            for hand in hands:
                choices.append(hand.pop(rng.randrange(len(hand))))
            rc=Counter(choices)
            for rank in choices:
                counts[rank]+=1
            while target<=10 and rc[target]==1:
                target+=1
            n_spent=sum(v<before for v in choices)
            n_harvest=sum(3-counts[v] for v in range(before,target))
            prior=sum(3-(counts[v]-rc[v]) for v in range(1,before))
            after=sum(3-counts[v] for v in range(1,target))
            if after!=prior-n_spent+n_harvest:
                raise AssertionError(("renewal violated",players,game,step))
            if not (0<=n_harvest<=2*(target-before)):
                raise AssertionError(("harvest bound violated",players,game,step))
            if any(counts[v]>3 for v in range(1,11)):
                raise AssertionError("physical three-copy rank exceeded")
            if after>prior:
                growth+=1
            if target>before:
                progress+=1
                harvest+=n_harvest
                if step==0:
                    first_progress+=1
                    first_harvest+=n_harvest
            spent+=n_spent
            rounds+=1
        wins+=int(target>10)
        if players==4 and target<=10 and sum(map(len,hands))!=2:
            raise AssertionError("FOUR must leave two physical unplayed cards")
    return dict(players=players,games=games,wins=wins,
                physical_rounds=rounds,progress_rows=progress,
                total_harvested_fillers=harvest,total_obsolete_spent=spent,
                net_growth_rounds=growth,first_round_progress=first_progress,
                first_round_harvest=first_harvest)


if __name__=="__main__":
    for p in (4,5,6):
        print("H452_COMPLETE "+json.dumps(independent_census(p),sort_keys=True),
              flush=True)
