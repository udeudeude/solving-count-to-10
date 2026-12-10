# H425 frozen protocol: independent rescuers may interfere

December 10, 2026. This charter was committed **before** inspecting H425
new original-deal outcomes. Focus entirely on the primary FOUR/FIVE/SIX
one-card standard counts, with SIX/FIVE especially relevant after H421.

## Question

H421 found that more than one distinct seat can *individually* save a
losing game after an otherwise fixed champion opening. The unexpected
hypothesis is that **those individually successful interventions may
interfere** if both seats choose their individually winning cards, even
when the two cards are DIFFERENT ranks. "More rescuers" might mean a
coordination hazard, not robust fault tolerance.

This is a postgame finite-exact question, NOT a viable private policy.
Each player's true hand is read solely after their full original
champion game. No hidden-hand values are fed into actual play.

## Frozen independent experiment

Six fresh ORIGINAL full 30-card seeded blocks of 300 physical deals:
FOUR 20406040000/20406041000; FIVE 20406050000/20406051000;
SIX 20406060000/20406061000. No overlap with H421, H417,
or any frozen championship confirmation. Deal with game.deal and
random.Random(start+i), play champion_standard separately per game
with Random(seed+10000000), one card per active player. Independent
full physical replay, attributed public cards and exact round caps:
FOUR 8/8/7/7 and **seven full rows** leaving two unused; FIVE 6 each
and six rows; SIX 5 each and five rows. No discussion after deal.

At the pre-penultimate boundary (5/4/3 completed rounds), enumerate
every physically legal joint first card, plus any mandatory terminal
row. Check every outcome using TWO differently implemented exact
oracles with per-choice equality assertions. For every losing champion
game, enumerate all one-seat winning substitute cards with other seats
fixed. If two DIFFERENT seats each have one or more winning substitute
cards, test the Cartesian product of their respective successful
substitutes when played simultaneously.

Report separate count-conditional finite-sample numbers: multiple
rescuers, paired substitute trials, jointly compatible trials, paired
**interference** trials, interference with equal substitute rank,
and interference with DISTINCT substitute ranks. Preserve at least one
full original-deal witness, attribution history, all seed-indexed
winner/feasibility/interference byte vectors, and both 300-deal blocks
separately. A zero count is an empirical bound, not proof of
population impossibility. The existential pair-interference witness,
if independently verified, is a finite mathematical counterexample
to monotone composition of unilateral repairs.

**Falsifier:** zero interfering pairs across all new qualifying worlds.
This result can fail completely, and that failure is useful.
No attempt to promote a new champion or consume untouched
championship holdouts is authorized by this offline diagnostic.
Independent source audit must recompute record arithmetic before
any pooled report is considered verified.

Existing qualified policies FOUR H384, FIVE H398, SIX H196 remain
frozen. Keep the December 2–8 seven-day pilot verdict unchanged.

## Prespecified geometry clarification (before valid source outcomes)

FOUR has one extra decision after its penultimate sixth row. The
champion can lose the seventh choice even though its unchanged sixth
row still permits some OTHER seventh choice to win. The forensic code
therefore classifies such a loss separately as `terminal_only_losing`
with minimum penultimate switch distance ZERO. It excludes this case
from the count of losses requiring one or more sixth-row rescuers, and
retains a separate byte flag. This is a correction to the first
execution's overstrong assertion, discovered in original source jobs
before any qualifying pair outcome was reported. FIVE and SIX have
forced last cards and cannot have this ambiguity.
