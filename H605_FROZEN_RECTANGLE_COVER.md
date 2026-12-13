# H605 frozen design: exact zero-error coordination rectangle cover

**Pre-registered on December 12/13, 2026, before running H605 original physical enumeration.** This design reacts to completed H604 source verification, not to any H605 results.

## New falsifiable hypothesis
Connectivity of H602 winning-action graphs dramatically UNDERSTATES the number of modes needed to avoid H604 recombination failure. Within even a connected winning component, its successful actions may form a nonrectangular zigzag. A shared public selector of a successful Cartesian action box is a finite zero-error coordination model. How many modes must cover *every* successful row?

## Formal target
At each actual original 4/5/6 fixed-prefix H597-H598 position, let W be the nonempty set of true physically recoverable penultimate joint rows, under perfect-information final-row cooperation. A **rectangle** R = S1 x ... x Sn is *safe* exactly when each nonempty S_i is a subset of that seat's physically present actions and R is a subset of W. Compute the EXACT minimum K of safe rectangles whose union is W; output fixed-length selector bits ceil(log2 K), and minimum number of connected components C of the winning-action graph. Prove C <= K <= |W|. Every positive-probability independent conditional product draw within a safe rectangle succeeds in the post-hoc oracle, and any zero-error finite mixture covering all of W needs at least K such product supports. Shared modes do not solve hidden-hand inference.

## Registered verification
- Exhaustively reconstruct all 57 selected ORIGINAL thirty-card deal prefixes, 4/5/6 respectively, from seeded deals and frozen legal champions; check all player card ownership, one card per active seat, public attribution, FOUR seven rounds/two unused, FIVE six, SIX five. Exhaust penultimate rows and physical final-row wins independently of H604 case code.
- Enumerate **all** nonempty per-seat subsets to build every possible safe rectangle, not just adjacent pairs. Remove dominated boxes and compute exact minimum cover with a branch-and-bound or dynamic program. Compare winning-row counts and topology component counts with H597/H602; if input is nonrectangular then K >= 2.
- Independent skeptical tiny-world brute force: every 255 nonempty winner sets in a Boolean 3-seat cube, verifying exact covering K against a separate iterative reachability algorithm. Include a connected nonrectangle L requiring K=2, complete rectangular face K=1, two isolated words K=2 and 3-element parity set K=3. Verify witness boxes exactly cover W without including losing moves.
- Freeze **all 57 case counts**, per-count histograms, cases K>C, bits, components, exhaustive enumerated source and examples. No statistical population extrapolation; this reuses H597 selected positions and is NOT a new sampled strategy experiment.
- Keep THREE two-distinct-card variant secondary; do not access championship holdouts or revise Dec 2-8 historical pilot. FOUR H384, FIVE H398, SIX H196 unchanged.

## Interpretation guard
The selector is a hindsight *communication-complexity* metric assuming W is globally known. It is neither evidence that public shared randomness reveals concealed hands, nor an implemented legal coordinated strategy. Stronger legal prospective 4/5/6 work remains necessary.
