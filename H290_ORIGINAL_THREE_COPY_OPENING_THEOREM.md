# H290 exact opening: three-copy private ownership, original STANDARD

December 8, 2026. This is **PROVED local rank-1 first-round mathematics**
for original 30-card FOUR, FIVE, SIX, not a complete-game strategy
or a claim of improvement over H262/H216/H196.

## Public appointment model

Before dealing, publicly select a nonempty set A of claimant seats.
On the simultaneous first round, each claimant **with at least one 1**
plays a 1; every other player plays a non-1 card. Each original
STANDARD hand has at least five cards, so nonclaimants can always find
a non-1. All plays are own-hand choices, without speech or any
opponent's hidden-card information.

Let s_i be original hand capacities, K=sum(s_i for i in A), and
D=choose(30,3)=4060. The three physical rank-1 cards are a uniform
three-subset of 30 labeled dealt positions. The following counts are
EXACT, covering all assignments:

- No designated claimant holds 1: Z=choose(30-K,3).
- Exactly one designated claimant seat holds one or more copies:
  U=sum over i in A of [choose(30-K+s_i,3)-choose(30-K,3)].
- At least two designated claimants hold a 1 and simultaneously play
  it: C=D-Z-U.

Thus the first-round probability of counting 1 is U/4060 and the
fatal immediate rank-1 collision probability is C/4060.

## Exact unrestricted subset search

All 109 nonempty sets across the three counts were examined, with
independent brute enumeration of the 4060 possible triples of original
deal slots per set: **442,540 comparisons**. Replaying first rounds
through the original one-card game engine checks physical legality.

| Original players | Best nominated seat set for unique 1 | Unique successes / 4060 | Collision probability |
|---|---|---:|---:|
| FOUR (8/8/7/7) | **One long-hand seat** | **2520/4060 = 62.07%** | 0 |
| FIVE (6 each) | **Two seats** | **2416/4060 = 59.51%** | 828/4060 = 20.39% |
| SIX (5 each) | **Two seats** | **2320/4060 = 57.14%** | 600/4060 = 14.78% |

Surprising asymmetry: appointing TWO short seats in FOUR gets only
2422/4060 (59.66%) unique successes while creating collisions;
appointing a SINGLE long seat strictly dominates it.

More generally, let one fatal collision be penalized by lambda>=0,
and maximize `U-lambda*C` over all claimant sets. The EXACT
upper envelope is:
1. FOUR: one LONG seat for every nonnegative penalty.
2. FIVE: two seats when lambda < **95/207**, one when greater, tied
   at the threshold.
3. SIX: two seats when lambda < **14/15**, one when greater, tied
   at the threshold.

All three regimes are checked by the complete 2^n-1 subset search,
not a heuristic. Other claimant configurations are weakly dominated.
A further proof extends to privately randomized *rank-1-presence-only*
decisions at each seat: conditioning on all three rank-1 holder slots,
the payoff as a function of one seat's decision probability is affine
with all other probabilities fixed; one can replace that probability
by zero or one without loss. Repeating for every seat yields a
deterministic optimum. Shared predeal mixtures cannot exceed its
average. **This does not cover policies conditioned on other private
card ranks, public history after round one, or whole-game success.**

## Reproducibility

[Exact executable proof and checks](h290_opening_claimant_threecopy.py)
and [independent skeptical original-game tests](test_h290_opening_claimant_threecopy.py).
The counts concern an ORIGINAL 3-copy opening, unlike H271/H277's
two-surviving-target late-game geometry. The mathematical purpose is
to calibrate a realistic collision/progress cost before proposing a
changed opening with its own original-deal posterior and genuinely
paired complete-game trials.

No oracle opponent-hand knowledge and no THREE variant analysis.
