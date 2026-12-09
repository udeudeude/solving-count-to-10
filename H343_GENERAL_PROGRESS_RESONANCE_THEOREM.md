# H343 exact generalized modular-resonance theorem: fixing one tempo can break another

**Mathematics, 9 December 2026.** Separate from the source-frozen H342 actual-game evaluation. This result changes **no H342 strategy, source, seeds, tests, or preregistered criterion**.

## Exact theorem

For `n >= 2` players and a pre-agreed deterministic nominal claimant `o(r) = (t_r - 1 + s*r) mod n`, suppose the PUBLIC next-needed target follows a constant arithmetic progression `t_r = t_0 + k*r`, where **k** is a nonnegative integer rank advance per round. Then

`o(r) = (t_0 - 1 + (k+s)*r) mod n`.

The first positive `L` satisfying `o(r+L)=o(r)` is **L=n/gcd(n,k+s)** (with `gcd(n,0)=n`). Thus the theoretical owner orbit reaches exactly `L` different seats. **Proof:** `L*(k+s) ≡ 0 mod n` iff `n/gcd(n,k+s)` divides `L`. The minimum such positive `L` follows. The claim is exact for modular arithmetic; a real game ends after 7/6/5 rounds and targets stop at 10, so a long theoretical period is usually **truncated** and cannot itself establish actual-game nominee coverage or victory.

The already frozen [H342](H342_FROZEN_MODULAR_RESONANCE.md) studies primarily **k=1**. But the generalized theorem reveals the opposite at **k=2**, an unexpected tradeoff:

| Players | Step s | Stalled k=0: period | +1 per round: period | +2 per round: period | +3 per round: period |
|---|---:|---:|---:|---:|---:|
| FOUR | +1 conventional | 4 | 2 | 4 | 1 |
| FOUR | **+2 H342 faster** | 2 | **4** | **1** | 4 |
| FOUR | -1 locked at k=1 | 4 | 1 | 4 | 2 |
| FIVE | +1 both same | 5 | 5 | 5 | 5 |
| FIVE | -1 | 5 | 1 | 5 | 5 |
| SIX | +1 conventional | 6 | 3 | 2 | 3 |
| SIX | **+4 H342 faster** | 3 | **6** | **1** | 6 |
| SIX | -1 | 6 | 1 | 6 | 3 |

In **both FOUR and SIX**, the step chosen to cure the **k=1** resonance creates a **complete ownership lock for k=2**. Conversely, conventional +1 spreads all FOUR claimants on k=2 but visits just 2/4 along k=1. FIVE's step +1 is relatively resistant to rank advances 0..3 because 5 is prime, but locks at k=4; that rank advance could terminate counting early depending on current target.

### Impossibility of a universally nonresonant fixed-step charter

For any fixed s and any n, choose a rank advance `k ≡ -s (mod n)`. Then `k+s ≡ 0 (mod n)`, making the owner **constant**. Therefore no time-linear fixed-step owner can give a full n-seat cycle for every possible arithmetic target progression. A finite real game may not permit all such long trajectories, so this is a theorem of fixed modular protocols, not a full-game impossibility theorem.

### Research implication and genuinely new counterintuitive hypothesis

Before asserting that the H342 "fixed" rotation is superior, measure actual target jumps in paired 4/5/6 games and the degree to which any run follows a constant k sufficiently long to matter. An adaptive step could use the most recent PUBLIC target change `k` to choose an `s` with `gcd(n,k+s)=1`, but its true effects must be measured with physical legal no-talk games and a newly conditioned posterior if integrated with exact endgame inference. Beware a second source of instability: changing s in response to the last public move changes which private hands could have generated subsequent actions, so original likelihood must be reconstructed, not borrowed from a fixed-s champion.

This theorem explains why the counterintuitive H342 experiment is a genuine falsifier rather than an assured improvement: **eliminating one modular resonance may create a more damaging one.** No H343 actual-game superiority is claimed and no previously untouched holdout was consumed.
