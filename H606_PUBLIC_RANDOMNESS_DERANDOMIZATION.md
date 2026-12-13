# H606: public shared randomness cannot improve optimal expected cooperative success

**December 12, 2026. This is a standard general derandomization theorem applied as a skeptical correction to H604/H605 follow-up proposals, not an original theorem or a new original-deal experiment.**

## The easily missed distinction

H604 proved that assembling players by independent marginal samples from successful *omniscient* joint moves can create losing combinations. A shared coin could restore joint-row correlations when a collection of successful plans is already known. But it does **not** follow that adding a public random coin improves the optimal LEGAL distributed strategy under a fixed deal distribution.

For any finite cooperative team game, fix a distribution D over original physical deals, independent of a prearranged public random seed S. Each player may see only its own hand, full public attributable history, its own past private memory and the public seed; no postdeal communication. Fixing S=s for *all* rounds and *all* possible public histories produces a deterministic, still-legally-implementable team protocol P_s. Therefore by Fubini/finite summation,

    E_{S,D}[win(P_S,D)] = E_S[E_D win(P_S,D)]
                       <= sup_s E_D win(P_s,D).

Thus **some deterministic preagreed protocol is at least as strong in expected success as the shared-randomness protocol**. Conditional public coin flips can be pre-sampled for every possible history and folded into S before dealing. Each policy then reacts deterministically to history and own hand exactly as before. Player-private randomization also cannot improve the unconstrained optimum, by fixing complete private random tapes jointly in advance when optimizing ex ante.

## Tiny exact example

Take successful 2-seat rows W={00,11}. Independent seatwise sampling of the two winning plans produces the losing 01 or 10 with probability 1/2. A shared fair coin choosing WHOLE row 00 or 11 wins with probability 1. But fixing the shared coin to always choose 00 ALSO wins with probability 1 for this *known* W. The advantage is joint consistency, not intrinsic randomization.

In an actual unknown deal, W varies, so an arbitrary fixed policy need not be good on every deal; the theorem guarantees existence of a fixed seed with no lower AVERAGE win probability than the randomized policy, for the specified deal distribution. It does not claim an easy way to discover that seed, any particular deal-pointwise dominance, or minimax dominance against a strategic adversary choosing a deal after seeing the fixed choice. If reproducibility, secrecy, or mixed-adversary objectives matter, randomization can still have practical or game-theoretic roles.

## Consequence for next original 4/5/6 research

Stop treating 'add a common coin' as a mechanism that by itself beats FOUR H384/FIVE H398/SIX H196. Prefer search over **deterministic correlated team codebooks**: seat-specific mappings from own residual hand and attributable public history to actions, with posterior conditioning on the SAME protocol; prospectively measure complete original deal wins on frozen independent paired 4/5/6 development cohorts. H605's K rectangle covers are retrospective full-information geometry, not sufficient to realize a codebook when W is hidden.
