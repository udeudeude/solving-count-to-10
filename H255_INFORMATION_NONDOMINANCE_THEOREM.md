# H255 theorem: more truthful resource-free markers need not mean more usable information

**Exact counterexample for every 4-, 5-, and 6-player STANDARD one-card game.** H253 has more truthful rank-1 markers and does not add false rank-1 markers relative to H251. This does **not** imply that the resulting observable message is Blackwell-more-informative than H251's original output. There are legal equal-weight original-card hidden-world pairs in which the new H253 sender card **loses one full bit**, and other pairs where it **gains one full bit**.

After a common physically realizable public first round counting ranks 1 and 2 (new target 3), compare the same designated sender's privately executable baseline: "play 2 if present; otherwise 1 if present; otherwise the smallest available card."

Within each count:
- World A: sender holds the current target 3, plus 1 and 2, and baseline plays obsolete 2. H251 says 2; H253 changes it to obsolete 1.
- World B: sender lacks 3 and 2, holds 1, and baseline plays 1. No alternative obsolete card 2 exists, so both H251 and H253 say 1. The A/B H251 signal 2/1 perfectly reveals target possession; the H253 signal 1/1 erases that information. Under equal prior on A/B: 1 bit to 0.
- World C: sender lacks 3 and 1, holds 2, and baseline plays 2. Both H251 and H253 say 2. The A/C H251 signal 2/2 reveals nothing, while H253 signal 1/2 perfectly distinguishes. Under equal prior on A/C: 0 bit to 1.

All three private states are physically reachable after exactly the same public first-round attributed card identities in each player count, from legal 30-card three-copies-per-rank partitions. Every seat retains its correct original STANDARD hand size. H255's independent source constructs these worlds and runs the original independent replay on the common public first round. The channel comparison itself is a conditional two-world mathematical experiment, **not a probability claim about how often such worlds occur in naturally dealt champion games**. Other seats may emit information too; the theorem concerns the **sender-card observation alone**, not the joint team transcript.

The surprise: adding a true positive to an already informative **negative** marker can destroy a distinction, even though the transformation only swaps obsolete cards and changes no immediate count. Resource dominance is not information dominance. Thus a policy with more total truthful signals, or even greater pooled empirical mutual information, cannot automatically be promoted to a superior strategy.

Test in H254's independent 4/5/6 natural cohort observational data whether this danger arises often, stratifying by public prefix and seat; only a policy-conditioned posterior and an actual complete-game victory trial can establish strategic usefulness.