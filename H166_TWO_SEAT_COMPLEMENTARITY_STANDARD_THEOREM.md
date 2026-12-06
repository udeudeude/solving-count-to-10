# H166: Strict two-seat decision complementarity is physically possible in FOUR, FIVE and SIX STANDARD

**Exact constructive proof, independently replayable.** Each of FOUR, FIVE and SIX one-card STANDARD admits a legal complete initial 30-card deal and a public attributed prefix with two players holding alternative cards such that the prescribed final-two-round game **loses if neither changes, loses if either alone changes, and wins if both change**. This is a real physical counting mechanism, not merely an abstract coordination-game analogy. It is an existence result, not a proof that any champion's exact deterministic opening reaches these particular transcripts or that a posterior-conditioned joint move raises its average victory rate.

The construction below lists each round as its cards in ascending player index order. The prefix is a public predeal convention consistent with each player's own original hand. After that prefix, each seat has the specified private remaining card(s). The fourth-column action vector denotes the *penultimate round* (round seven for FOUR, five for FIVE, four for SIX); everyone with an unspent card is forced to play their last card in the final round. The two specified independent switches are decided by an alternative *publicly precommitted* convention. No hidden opponents' cards inform live choices.

| STANDARD | Public prefix simultaneous rounds | Target after prefix | Remaining private cards by seat | Penultimate baseline | Two switches |
|---|---|---:|---|---|---|
| FOUR | (6,2,3,1); (5,10,7,8); (9,2,5,1); (9,7,4,3); (1,10,5,8); (6,7,2,4) | 8 | (9,10), (6,8), (3), (4) | (10,6,3,4) | seat 0: 10→9; seat 1: 6→8 |
| FIVE | (9,6,4,6,1); (10,8,7,8,3); (3,2,1,7,5); (5,6,4,9,2) | 7 | (1,2), (8,10), (7,9), (3,4), (5,10) | (2,8,9,4,5) | seat 1: 8→10; seat 2: 9→7 |
| SIX | (4,5,2,3,1,8); (1,8,10,3,10,6); (7,1,9,7,5,5) | 7 | (9,9), (4,10), (3,6), (6,7), (2,8), (2,4) | (9,10,6,6,8,2) | seat 1: 10→4; seat 4: 8→2 |

Each row reconstructs exactly three physical copies of each rank 1..10 and initial hand sizes FOUR 8/8/7/7, FIVE 6/6/6/6/6, SIX 5/5/5/5/5/5. All prescribed public moves are held by the acting seat when played, and all public outcomes follow the original game's unique-rank forwarding rule.

### Four exact counterfactual games per count

| Players | Neither switches | First only | Second only | Both switch |
|---|---|---|---|---|
| FOUR | loss, final target 10 | loss, final target 9 | loss, final target 10 | **win, target 11** |
| FIVE | loss, final target 8 | loss, final target 9 | loss, final target 10 | **win, target 11** |
| SIX | loss, final target 8 | loss, final target 8 | loss, final target 10 | **win, target 11** |

The independent skeptical [original game test](test_h166_multicount_joint_witness.py) runs all twelve full games, verifies card conservation and uneven FOUR hand exhaustion, and independently replays complete public traces. In TWO-player game-theory language these physical arrangements implement an *AND gate*; neither unilateral deviation has a payoff benefit, while the joint one does. Thus an optimizer limited to single-seat variations can be locally stuck even if its exact probabilities and priors are impeccable.

**Critical qualification:** A constructive exact physical world by itself does not show a *positive posterior weighted mass* for these changes in an actually reachable champion public history. H165 separately tests that considerably stronger empirical claim for SIX using an independent original-labeled-deal posterior and paired, complete original games. Its finding of strict pairwise improvements belongs in its completed-results document, not in this existence proof.

[H165 frozen developmental protocol](H165_JOINT_CODEBOOK_PROTOCOL.md) · [Source of constructed witnesses](test_h166_multicount_joint_witness.py).


**Independent verification:** [H166 original-engine Actions run 47638963495](https://github.com/udeudeude/solving-count-to-10/actions/runs/47638963495) completed SUCCESS, including all 4/5/6 foundational STANDARD tests, the earlier six-player witness and these new twelve physically realized counterfactual games. This is stronger than private local standalone replay, although the public-prefix observations remain constructive rather than champion-policy samples.
