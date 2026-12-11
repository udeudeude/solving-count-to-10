"""H488: primary 4/5/6 STANDARD original-deal terminal-ten opportunity ceiling.

A public-history-only proxy hypercut is tested for FIVE/SIX, but the principal
measurement is a *retrospective* exact response oracle computed AFTER
play. It is NOT a legal team policy. Do not call proxy weights a calibrated
champion-conditioned posterior. All original heads share the champion prefix.
"""
import argparse
import json
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random
from game import deal, play
from standard_champions import champion_standard
from h476_independent_endgame_hamming_audit import replay
from h487_public_hypercut import solve

PHASE = {4: 6, 5: 4, 6: 3}
LIMIT = {4: 7, 5: 6, 6: 5}
BLOCKS = {n: (20408900000 + n*10000, 20408901000 + n*10000)
          for n in PHASE}


def public_proxy_cut(n, history):
    """Predeal-agreed rule: use *only* attributable prior plays.

    Weight each seat inversely to how many tens it visibly spent. This
    represents a falsifiable heuristic, NOT a true Bayesian posterior.
    """
    if n not in (5, 6):
        raise ValueError("only equal-two-card five/six response")
    spent = Counter(seat for _, moves, _ in history
                    for seat, card in moves if card == 10)
    strength = [1.0/(1 + 2*spent[i]) for i in range(n)]
    edge = {seats: strength[seats[0]]*strength[seats[1]]
            for seats in combinations(range(n), 2)}
    triple = {seats: strength[seats[0]]*strength[seats[1]]*
              strength[seats[2]]
              for seats in combinations(range(n), 3)}
    return frozenset(solve(n, edge, triple)["coalition"])


class PublicProxy:
    def __init__(self, n, mode):
        if n not in (5, 6) or mode not in ("proxy", "balanced"):
            raise ValueError("FIVE/SIX only")
        self.n, self.mode = n, mode
        self.champion = champion_standard(n)

    def __call__(self, hand, target, history, seat, rng):
        if len(history) == PHASE[self.n] and target == 10:
            eager = (public_proxy_cut(self.n, history) if
                     self.mode == "proxy" else frozenset(range(self.n//2)))
            return 10 if seat in eager and 10 in hand else min(hand)
        if len(history) > PHASE[self.n] and len(hand) == 1:
            return hand[0]
        return self.champion(hand, target, history, seat, rng)


def remaining_from_public_prefix(original, prefix):
    """Retrospective analysis ONLY. Never called by any playing policy."""
    remaining = [list(h) for h in original]
    for _, moves, _ in prefix:
        for seat, v in moves:
            remaining[seat].remove(v)
    return remaining


def physical_terminal_oracle(remaining, n):
    """Exact clairvoyant fixed-prefix response ceiling, after gameplay.

    Enumerate EVERY distinct legal simultaneous selection. FOUR has just
    its final seventh row; FIVE/SIX have one choice row and compulsory final.
    """
    if n not in PHASE:
        raise ValueError("primary standard variants only")
    if n == 4:
        assert list(map(len, remaining)) == [2, 2, 1, 1]
    else:
        assert all(len(h) == 2 for h in remaining)
    for actions in product(*(sorted(set(h)) for h in remaining)):
        if actions.count(10) == 1:
            return True
        if n == 4:
            continue
        rest = [list(h) for h in remaining]
        for h, v in zip(rest, actions):
            h.remove(v)
        if sum(h[0] == 10 for h in rest) == 1:
            return True
    return False


def paired_p(a, b):
    total = a+b
    if total == 0:
        return 1.0
    k = min(a, b)
    return min(1.0, 2*sum(comb(total, x) for x in range(k+1))/2**total)


def trial(n, start, games=300):
    if n not in PHASE or start not in BLOCKS[n] or not 2 <= games <= 300:
        raise ValueError("pre-frozen 4/5/6 original development block only")
    arms = ("champion",) if n == 4 else ("champion", "balanced", "proxy")
    flags = {name: bytearray(games) for name in arms}
    ceiling = bytearray(games)
    opportunities = bytearray(games)
    counts = Counter()
    witnesses = {}
    for i in range(games):
        seed = start+i
        hands = deal(n, Random(seed))
        assert list(map(len, hands)) == ([8,8,7,7] if n==4 else [30//n]*n)
        assert Counter(x for h in hands for x in h) == Counter(
            {v:3 for v in range(1,11)})
        policies = {"champion": champion_standard(n)}
        if n in (5, 6):
            policies["balanced"] = PublicProxy(n, "balanced")
            policies["proxy"] = PublicProxy(n, "proxy")
        histories = {}
        for name, policy in policies.items():
            won, history = play(hands, policy, Random(seed+10000000),
                                trace=True, cards_per_turn=1)
            assert replay(hands, history, n) == won
            assert len(history) <= LIMIT[n]
            if not won:
                assert len(history) == LIMIT[n]
            for _, moves, _ in history:
                assert tuple(j for j, _ in moves) == tuple(range(n))
            flags[name][i] = int(won)
            histories[name] = history
        baseline = histories["champion"]
        for arm in arms[1:]:
            challenger = histories[arm]
            assert baseline[:min(PHASE[n],len(baseline),len(challenger))] == (
                challenger[:min(PHASE[n],len(baseline),len(challenger))])
        ceiling[i] = flags["champion"][i]
        if len(baseline) > PHASE[n] and baseline[PHASE[n]][0] == 10:
            opportunities[i] = 1
            counts["public_target10"] += 1
            remaining = remaining_from_public_prefix(hands, baseline[:PHASE[n]])
            assert list(map(len, remaining)) == ([2,2,1,1] if n==4
                                                 else [2]*n)
            best = physical_terminal_oracle(remaining, n)
            ceiling[i] = int(best)
            assert best or not flags["champion"][i]
            counts["terminal10_heroic_oracle_win"] += int(best)
            counts["terminal10_champion_win"] += int(flags["champion"][i])
            if best and not flags["champion"][i]:
                counts["terminal10_champion_repairable_loss"] += 1
                witnesses.setdefault("oracle_rescue",seed)
            ten = tuple(h.count(10) for h in remaining)
            counts["ten_remaining_"+str(sum(ten))] += 1
            counts["ten_holders_"+str(sum(c>0 for c in ten))] += 1
            if n in (5, 6):
                assert best == (sum(ten) >= 1)
                cut = public_proxy_cut(n, baseline[:PHASE[n]])
                old = frozenset(range(n//2))
                counts["proxy_cut_differs_from_balanced"] += int(
                    cut not in (old, frozenset(range(n))-old))
                counts["prior_public_tens_"+str(sum(
                    v == 10 for _, moves, _ in baseline[:PHASE[n]]
                    for _, v in moves))] += 1
                if cut not in (old, frozenset(range(n))-old):
                    witnesses.setdefault("different_public_cut",seed)
        if (i+1) % 50 == 0:
            print("H488_PROGRESS",n,start,i+1,flush=True)
    assert all(x >= y for x,y in zip(ceiling, flags["champion"]))
    wins = {k: sum(v) for k,v in flags.items()}
    comparison = {}
    for arm in arms[1:]:
        rescues = sum(a and not b for a,b in zip(flags[arm],flags["champion"]))
        regressions = sum(b and not a for a,b in zip(flags[arm],flags["champion"]))
        comparison[arm] = {"rescues":rescues,"regressions":regressions,
                            "p":paired_p(rescues,regressions)}
        if rescues: witnesses.setdefault(arm+"_rescue",start+next(
            j for j in range(games) if flags[arm][j] and not flags["champion"][j]))
        if regressions: witnesses.setdefault(arm+"_regression",start+next(
            j for j in range(games) if flags["champion"][j] and not flags[arm][j]))
    output = {
        "experiment":"H488","n":n,"start":start,"games":games,
        "wins":wins,"max_fixed_prefix_terminal10_oracle_wins":sum(ceiling),
        "opportunities":sum(opportunities),
        "counts":dict(counts),"against_champion":comparison,
        "witnesses":witnesses,
        "flags_hex":{name:bytes(bits).hex() for name,bits in flags.items()},
        "oracle_hex":bytes(ceiling).hex(),
        "opportunities_hex":bytes(opportunities).hex(),
        "status":"development-only: oracle is AFTER-game hidden-hand upper bound"
    }
    print("H488_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--players",type=int,required=True,choices=(4,5,6))
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=300)
    args = parser.parse_args()
    trial(args.players,args.start,args.games)
