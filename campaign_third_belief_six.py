"""December 13 campaign: genuinely policy-conditioned SIX third-round team planning.

A COMMON-public-belief planner designs a table mapping each PRIVATE three-card
hand/seat to a third action. Offline rollouts use only hypothetical full hands
drawn from the original physical-deal posterior; no actual opposing private
card is ever passed to a live player. Its rollout shield is a surrogate for
full game reward, NOT a claim to the fourth-round H196 posterior.

Crucially fourth-round actual play uses a DIFFERENT original-deal posterior
which replays this exact new third policy via reference_id campaign_third_belief
in exact_public_team_six. Do not borrow old H196 tables on changed openings.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement
from math import comb, factorial, prod
from random import Random
import argparse
import json

from campaign_public_belief_preflight import candidates, StateCapReached
from exact_belief import prior_play_compatible
from final_round_reservation import advance, independent_replay
from game import deal, play
from policy_conditioned_posterior import actual_shield
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six

CAP = 20000
SAMPLES = 96
PASSES = 2
STARTS = (20817060000, 20817160000)
GAMES = 12


def public_seed(public):
    """A fixed public coin, not a secret training seed or Python hash()."""
    return int.from_bytes(sha256(repr(tuple(public)).encode()).digest()[:8], "big")


@lru_cache(maxsize=96)
def posterior_worlds(public):
    """Draw TWO exact physical-deal-weighted, policy-compatible disjoint samples.

    Unordered initial hands have multiplicity 5! / product_r(count_r!).
    Across seats, this differs from the remaining-18-card exposure posterior
    because the first two actions were rank-dependent private-hand choices.
    """
    public = tuple(public)
    if len(public) != 2 or any(
        tuple(s for s, _v in moves) != tuple(range(6))
        for _target, moves, _after in public
    ):
        raise ValueError("two fully attributable SIX rows required")
    spent = Counter(v for _t, moves, _after in public for _s, v in moves)
    counts = tuple(3-spent[v] for v in range(1, 11))
    if min(counts) < 0 or sum(counts) != 18:
        raise ValueError("not a physical original-30-card prefix")
    shown = tuple(Counter(v for _before, moves, _after in public
                          for s, v in moves if s == seat) for seat in range(6))
    available = candidates(counts)
    opening = pre_h191_standard(6)
    options = tuple(tuple(tri for tri in available
                          if prior_play_compatible(opening, tri, public, seat))
                    for seat in range(6))
    if any(not group for group in options):
        raise AssertionError("zero local original-deal belief support")
    values = tuple({tri: factorial(5) // prod(
        factorial((shown[seat]+Counter(tri))[rank]) for rank in range(1, 11))
                    for tri in options[seat]} for seat in range(6))
    calls = [0]

    @lru_cache(maxsize=None)
    def count_worlds(seat, remaining):
        calls[0] += 1
        if calls[0] > CAP:
            raise StateCapReached()
        if seat == 6:
            return int(all(n == 0 for n in remaining))
        result = 0
        for tri in options[seat]:
            remaining2 = list(remaining)
            for r in tri:
                remaining2[r-1] -= 1
            if min(remaining2) < 0:
                continue
            result += values[seat][tri] * count_worlds(seat+1,tuple(remaining2))
        return result

    try:
        mass = count_worlds(0, counts)
    except StateCapReached:
        return (), (), 0, calls[0], True
    if mass <= 0:
        raise AssertionError("no globally compatible original initial deals")
    rng = Random(public_seed(public))
    sampled = []
    for _ in range(2*SAMPLES):
        remaining = counts
        hands = []
        for seat in range(6):
            total = count_worlds(seat,remaining)
            ticket = rng.randrange(total)
            cumulative = 0
            chosen = None
            for tri in options[seat]:
                rem = list(remaining)
                for r in tri:
                    rem[r-1] -= 1
                if min(rem) < 0:
                    continue
                weight = values[seat][tri] * count_worlds(seat+1,tuple(rem))
                cumulative += weight
                if chosen is None and ticket < cumulative:
                    chosen = (tri,tuple(rem))
                    break
            if chosen is None:
                raise AssertionError("weighted posterior sampler failed to normalize")
            tri, remaining = chosen
            hands.append(tri)
        if any(remaining):
            raise AssertionError("sampled a physically impossible deal")
        sampled.append(tuple(hands))
    return tuple(sampled[:SAMPLES]),tuple(sampled[SAMPLES:]),mass,calls[0],False


@lru_cache(maxsize=96)
def shared_third_plan(public):
    """Joint, deterministic, PUBLIC table computed before revealing row three.

    Each seat looks up only its own private triple. Tables are trained on
    hypothetical original-deal worlds, and accepted only with improved
    COMPLETE-GAME wins on independent worlds from the SAME correct posterior.
    """
    public = tuple(public)
    train,validation,mass,states,capped = posterior_worlds(public)
    if capped:
        return ({}, dict(capped=True,states=states,flips=0,
                          validation_rescues=0,validation_regressions=0))
    target = public[-1][2]
    reference = pre_h191_standard(6)
    surrogate = actual_shield(6)

    @lru_cache(maxsize=None)
    def old_action(seat,tri):
        action = reference(tri,target,public,seat,Random(0))
        if action not in tri:
            raise AssertionError("reference chose an absent card")
        return action

    def actions(world,tables):
        return tuple(tables.get((seat,world[seat]),old_action(seat,world[seat]))
                     for seat in range(6))

    @lru_cache(maxsize=40000)
    def completed_win(world,first_moves):
        hands = [list(tri) for tri in world]
        history = list(public)
        current = target
        for turn in range(2,5):
            if turn == 2:
                played = first_moves
            else:
                played = tuple(surrogate(tuple(hands[s]),current,tuple(history),
                                         s,Random(0)) for s in range(6))
            if any(played[s] not in hands[s] for s in range(6)):
                raise AssertionError("surrogate made an impossible private move")
            for s in range(6):
                hands[s].remove(played[s])
            following = advance(current,played)
            history.append((current,tuple(enumerate(played)),following))
            current = following
            if current > 10:
                return 1
        return 0

    by_seat = tuple(sorted({world[seat] for world in train})
                    for seat in range(6))
    tables = {}
    for _ in range(PASSES):
        changed = 0
        for seat in (0,3,1,4,2,5):
            for tri in by_seat[seat]:
                if len(set(tri)) == 1:
                    continue
                matching = tuple(w for w in train if w[seat] == tri)
                if len(matching) < 3:
                    continue
                old = tables.get((seat,tri),old_action(seat,tri))
                baseline = sum(completed_win(w,actions(w,tables))
                               for w in matching)
                best = old
                best_score = baseline
                for candidate in sorted(set(tri)):
                    if candidate == old:
                        continue
                    score = 0
                    for world in matching:
                        choices = list(actions(world,tables))
                        choices[seat] = candidate
                        score += completed_win(world,tuple(choices))
                    if score > best_score:
                        best,best_score = candidate,score
                if best != old and best_score - baseline >= 2:
                    tables[seat,tri] = best
                    changed += 1
        if not changed:
            break

    # No sample-trained table may be deployed without independent posterior
    # holdout evidence on full *surrogate* game wins. This is NOT an H196 win
    # gate, merely a guard against grossly overfitting the training worlds.
    orig = tuple(completed_win(w,actions(w,{})) for w in validation)
    new = tuple(completed_win(w,actions(w,tables)) for w in validation)
    rescues = sum(n and not o for n,o in zip(new,orig))
    regressions = sum(o and not n for n,o in zip(new,orig))
    accepted = rescues - regressions >= 2
    if not accepted:
        tables = {}
    return (tables,dict(capped=False,states=states,posterior_mass=mass,
                        sampled_train=SAMPLES,sampled_validation=SAMPLES,
                        flips=len(tables),validation_rescues=rescues,
                        validation_regressions=regressions,
                        accepted=accepted))


@dataclass(frozen=True)
class CampaignThirdOpening:
    """Exact public codebook used BOTH in real round-three and in Bayesian replay."""
    def __call__(self,hand,target,history,seat,rng):
        if len(history) < 2:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        if len(history) == 2 and len(hand) == 3:
            tables,_stats = shared_third_plan(tuple(history))
            return tables.get((seat,tuple(sorted(hand))),
                              pre_h191_standard(6)(hand,target,history,seat,rng))
        # A legal non-Bayesian fallback at round four, used to seed the
        # correctly conditioned team planner. H196's old Bayes table must
        # never be used on this changed opening.
        return pre_h126_six()(hand,target,history,seat,rng)


@dataclass(frozen=True)
class CampaignThirdCoherentSix:
    def __call__(self,hand,target,history,seat,rng):
        if len(history) < 3:
            return CampaignThirdOpening()(hand,target,history,seat,rng)
        if len(history) == 3 and len(hand) == 2:
            # If the entire publicly agreed third table is empty, the third
            # charter is IDENTICAL to H196 for every compatible private hand.
            # Retain its proven original-policy-conditioned endgame exactly.
            third_table,_third_meta = shared_third_plan(tuple(history[:2]))
            if not third_table:
                return champion_standard(6)(hand,target,history,seat,rng)
            from exact_public_team_six import exact_public_team_plan_six
            tables,mass,stats = exact_public_team_plan_six(
                tuple(history),10000,2,"best",
                "campaign_third_belief","initial","portfolio")
            if tables:
                private = tuple(sorted(hand))
                if private not in tables[seat]:
                    raise AssertionError(("new original posterior excludes true hand",
                                          seat,private,history))
                return tables[seat][private]
            return pre_h126_six()(hand,target,history,seat,rng)
        return pre_h126_six()(hand,target,history,seat,rng)


def exact_p(rescues, regressions):
    n=rescues+regressions
    if not n: return 1.0
    return min(1.0,2*sum(comb(n,k) for k in range(min(rescues,regressions)+1))/2**n)


def cohort(start,games=GAMES):
    if start not in STARTS or games != GAMES:
        raise ValueError("only two frozen 12-deal development cohorts")
    flags={"H196":bytearray(),"new_third":bytearray()}
    count=Counter()
    witnesses={}
    for index in range(games):
        seed=start+index
        original=deal(6,Random(seed))
        assert all(len(h)==5 for h in original)
        assert Counter(v for h in original for v in h)==Counter(
            {v:3 for v in range(1,11)})
        histories={}
        for name,policy in (("H196",champion_standard(6)),
                            ("new_third",CampaignThirdCoherentSix())):
            won,history=play(original,policy,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            assert (independent_replay(original,history)>10)==won
            assert len(history)<=5
            assert all(tuple(s for s,_v in moves)==tuple(range(6))
                       for _before,moves,_after in history)
            flags[name].append(int(won))
            histories[name]=history
        newer=histories["new_third"]
        old=histories["H196"]
        assert newer[:2]==old[:2],("first two rounds changed",seed)
        if len(newer)>2:
            plan,diag=shared_third_plan(tuple(newer[:2]))
            count["prefixes"]+=1
            count["plan_accepted"]+=int(diag.get("accepted",False))
            count["capped"]+=int(diag["capped"])
            count["third_types_changed"]+=len(plan)
            if newer[2]!=old[2]:
                count["actual_third_row_changed"]+=1
                witnesses.setdefault("first_changed_third_row",seed)
        if len(newer)>3:
            before=newer[:3]
            left=[list(h) for h in original]
            for _start,moves,_end in before:
                for s,v in moves:left[s].remove(v)
            for seat in range(6):
                assert prior_play_compatible(CampaignThirdOpening(),
                    tuple(sorted(left[seat])),before,seat),(
                        "true physical hand contradicts updated original likelihood",
                        seed,seat)
            count["post_third_true_support_checked"]+=1
        if flags["new_third"][-1] and not flags["H196"][-1]:
            witnesses.setdefault("first_rescue",seed)
        if flags["H196"][-1] and not flags["new_third"][-1]:
            witnesses.setdefault("first_regression",seed)
    new,old=flags["new_third"],flags["H196"]
    rescues=sum(a and not b for a,b in zip(new,old))
    regressions=sum(b and not a for a,b in zip(new,old))
    record=dict(start=start,games=games,
                wins={k:sum(v) for k,v in flags.items()},
                flags_hex={k:bytes(v).hex() for k,v in flags.items()},
                rescues=rescues,regressions=regressions,
                delta_percentage_points=100*(rescues-regressions)/games,
                paired_exact_p=exact_p(rescues,regressions),
                diagnostics=dict(count),witnesses=witnesses,
                changed_third_likelihood_replayed=True,
                physical_games_independently_replayed=True,
                qualification_holds_used=False)
    print("CAMPAIGN_THIRD_BELIEF_SIX "+json.dumps(record,sort_keys=True),flush=True)
    return record


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,choices=STARTS,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    args=p.parse_args()
    cohort(args.start,args.games)
