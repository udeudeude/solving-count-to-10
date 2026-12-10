# H428: Rescuer interference is possible, but not inevitable

December 10, 2026. An exact ORIGINAL 30-card constructive proof for
FIVE and SIX standard demonstrates the **opposite** of H426's destructive
composition examples. There are valid publicly attributable prefixes
at target 9 for which an incumbent team loses, but either of two
single-seat penultimate substitutions wins and **both substitutions
together also win**. Substitute ranks differ: seat 2 plays 9 instead
of 4, while seat 3 plays 5 instead of 10.

This is a counterexample to upgrading H426's *existence theorem*
into the false universal rule "two individually successful repairs
always interfere."

Executable source:
[h428_compatible_rescuer_counterexample.py](h428_compatible_rescuer_counterexample.py)
reconstructs full initial original deck and each seat's personal
hand, checks triples, every public row, final forced cards,
independent physical engine replay, and all four counterfactual
outcomes. No opponents' true hands are fed to a live policy.

**FIVE witness:** public prefix of four rows
(9,9,1,2,3), (4,5,6,7,8), (1,2,6,7,10),
(1,7,8,8,10), reaching target9. Residual private
hands for this offline *proof*: (2,5), (3,6), (9,4),
(10,5), (4,3). Incumbent fifth row (2,3,4,10,4)
loses; seat2-only (2,3,9,10,4) wins immediately
through unique9 and10; seat3-only (2,3,4,5,4)
wins through final unique9 then10; changing both
(2,3,9,5,4) wins through fifth-round 9 and sixth-round 10.

**SIX witness:** three public prefix rows
(9,9,1,2,3,4), (5,6,7,8,10,10),
(1,2,6,7,8,8). Residual hands (2,5), (3,6),
(9,4), (10,5), (4,3), (1,7). The same
four outcome pattern holds with last seat's public choice1.
Each constructed deal has three copies of ranks1..10
and five cards in each six-player initial hand.

**Interpretation:** The joint benefit landscape is neither
monotonically improving nor universally antagonistic. H426 shows
independent rescue actions can destroy one another. H428 shows
they can also combine successfully. The empirical H425
fresh-deal count must decide which pattern is common
under current champion openings; neither theorem says anything
about players discovering hidden winning alternatives.

No champion promotion, no virgin championship holdouts,
no three-player optimization, no postdeal discussion.
