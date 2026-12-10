# H451 exact obsolete-filler renewal theorem: progress replenishes the bank

December 10, 2026. A proof about the 30-card, three-copies-per-rank original-deck STANDARD game in FOUR/FIVE/SIX. Not a strategy improvement.

## Statement

Let a legally attributed simultaneous one-card round begin at public current target t and end at t' (t<=t'<=11). Let O_before denote the number of **physically unplayed** ranks lower than t. Let X be the number of rank-<t cards played in this round. For each rank v in [t,t'-1], let c_after(v) be the complete PUBLIC number of revealed copies of v after this simultaneous round.

Then exactly:

**O_after = O_before - X + sum_{v=t}^{t'-1} (3 - c_after(v)).**

Write H for the final sum, the **harvest** of newly obsolete copies when successful singleton counting advances over those ranks. Since every traversed rank was played *exactly once in this round* (the game counts only unique cards), its final revealed multiplicity is at least 1, so **0 <= H <= 2(t'-t)**. The bank is PUBLICLY reconstructible: O=sum_{v<t}(3-c_public(v)); no opponent hand inspection is necessary.

## Proof

Partition all unplayed ranks below t' after the round into (A) cards of ranks already below t, which numbered O_before and lose exactly X played copies this round, and (B) remaining cards of newly traversed ranks t through t'-1, of which precisely 3-c_after(v) copies per rank remain. Both sets are disjoint and exhaust all unplayed obsolete cards. Their cardinalities add to the displayed identity. A rank can be traversed only if it occurs exactly once in the current row, so at least one of its three original copies has been revealed, establishing the 2-per-traversed-rank upper bound.

## Counterintuitive consequence

**Obsolete cards are not a fixed stock to hoard. Successful counting can manufacture up to TWO fresh harmless filler cards for each rank counted.** A legal first simultaneous FOUR/FIVE/SIX row containing exactly one rank 1 (and other seats playing different numbers >1) starts with zero obsolete cards, spends zero, progresses to target 2, and leaves exactly two rank-1 copies as future fillers. More radically, a row traversing several ranks can replenish more fillers than there are players.

This does not imply playing a target early is always beneficial: H422 provides legal counterexamples in which doing so destroys the eventual winning schedule. Nor does this renewal identity show any improvement to H384/H398/H196, as resource creation and simultaneous collision risk interact.

## Verification and consequences for H450

[Executable renewal source](h451_filler_renewal.py) and [independent skeptical tests](test_h451_filler_renewal.py) check exact original 30-card 4/5/6 games, their public rows, independently reconstructed remaining physical hands (tests only), all original FOUR seven-round endings, and deliberately forged public rows. The [verification workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h451-filler-renewal.yml) reports independent status.

H450's 'target-now for one nominated player at low public filler stock' has **two** potentially competing causal channels: it preserves an already-obsolete personal card *and* may cause progress that harvests remaining copies of the crossed rank. The cost is greater immediate duplicate-target collision probability. Original paired winner flags, not this accounting identity, will decide whether that protocol actually helps.

Formal status: exact theorem conditioned on the original play rules; no population win-probability estimate; no private-card information transmitted; original THREE variant not optimized.
