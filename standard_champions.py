"""Reproducible computational STANDARD champions (one card per active player).

For experiment reproducibility, baseline_standard preserves the unguarded
policies used in earlier tests. champion_standard returns the latest policies
validated on independent untouched physical-deal holdouts for FOUR/FIVE/SIX.
FOUR H262 was requalified on legal seven-round H339 holdouts and superseded
by H384 after H388's two untouched 3,000-deal blocks and H392 archive audit.
The invalid historical eighth-round claims remain withdrawn.
Neither interface reveals opponents' unplayed cards to the policy.
"""
from dual_late_four import DualLateFour
from late_four_specialist import reference_four
from public_team_five import PublicTeamFive
from policy_conditioned_posterior import actual_shield


def baseline_standard(players):
    """Pre-H92 champion: the frozen comparison for original H92 holdouts."""
    if players == 4:
        return DualLateFour(reference_four(), 1)
    if players == 5:
        return PublicTeamFive("best", 3, "shield")
    if players == 6:
        return actual_shield(6)
    raise ValueError("FOUR/FIVE/SIX one-card STANDARD only")


def pre_h97_four():
    """Frozen H92 guarded FOUR control for H95/H96/H97 reproducibility."""
    from private_monopoly_certificate_standard import PrivateMonopolyShield
    return PrivateMonopolyShield(4, baseline_standard(4))


def pre_h110_four():
    """Frozen H97 FOUR champion used as H110 independent holdout control."""
    from frontier_risk_tax_standard import FrontierRiskTax
    return FrontierRiskTax(4, pre_h97_four(), 1, "obsolete")


def pre_h116_six():
    """Frozen SIX shield; original H106/H116/H117/H118 comparator."""
    return actual_shield(6)


def pre_h126_six():
    """Frozen H116 SIX winner for original controls and comparison."""
    from anonymous_terminal_standard import AnonymousTerminal
    return AnonymousTerminal(6, pre_h116_six(), "all", 0, True)


def pre_h127_five():
    """Frozen H75 FIVE winner for original controls and comparison."""
    return baseline_standard(5)


def pre_h141_five():
    """Frozen independently confirmed H127 FIVE champion for H141/H142 comparison."""
    from h124_correct_five import CorrectedChampionFive
    return CorrectedChampionFive(2)


def pre_h129_four():
    """Frozen H110 FOUR champion; original H128/H129 source reference."""
    from anonymous_terminal_standard import AnonymousTerminal
    return AnonymousTerminal(4, pre_h110_four(), "all", 0, True)


def pre_h154_four():
    """Frozen H129 FOUR public-team champion for all pre-H160 controls."""
    from h128_four_true_prior import CorrectedFourTeam
    return CorrectedFourTeam(2, "initial")


def pre_h156_five():
    """Frozen H141 FIVE last-copy self-consistent champion for historical controls."""
    from h141_selfconsistent_five import H141TrueOpeningFive
    return H141TrueOpeningFive("last", 5000, 2)


def pre_h160_standard(players):
    """Frozen H129/H141/H126 champions just BEFORE the H160 promotions.

    Historical multi-count experiments must never silently switch controls
    when current champions change. SIX is constructed explicitly, too.
    """
    if players == 4:
        return pre_h154_four()
    if players == 5:
        return pre_h156_five()
    if players == 6:
        from h122_physical_posterior_six import CorrectedTeamSix
        return CorrectedTeamSix(10000, False, 2)
    raise ValueError("FOUR/FIVE/SIX one-card STANDARD only")


def pre_h191_standard(players):
    """Frozen H154/H156/H126 champions used to generate H181-H190 evidence.

    DO NOT route this through champion_standard, which now promotes FOUR/FIVE.
    This also prevents the H186 opening reference from recursing into itself.
    """
    if players == 4:
        from h154_reserve_four import H154ReserveFour
        return H154ReserveFour("reserve_triple_near", 2)
    if players == 5:
        from h156_reserve_five import H156ReserveFive
        return H156ReserveFive("reserve_pair_crowded", 5000, 2)
    if players == 6:
        from h122_physical_posterior_six import CorrectedTeamSix
        return CorrectedTeamSix(10000, False, 2)
    raise ValueError("FOUR/FIVE/SIX one-card STANDARD only")


def pre_h222_four():
    """Freeze H189 FOUR for historical H217/H221 controls after H220 promotion."""
    from h189_count_four import H189CountFour
    return H189CountFour("count_rotate_certificate", 2)


def pre_h218_five():
    """Frozen H188 FIVE control for H216/H218 original, untouched confirmation."""
    from h188_count_five import H188CountFive
    return H188CountFive("count_rotate_certificate", 5000, 2)


def pre_h395_four():
    """Frozen H262 seven-round champion for all original H384-H394 comparisons."""
    from h262_public_ten_mutex import H262CoherentFour
    return H262CoherentFour()


def champion_standard(players):
    """Qualified FOUR/FIVE/SIX original-physical independent-holdout champions."""
    if players == 4:
        from h384_early_slot_coherent_four import H384CoherentFour
        return H384CoherentFour("bayes")
    if players == 5:
        from h216_five_portfolio import H216FivePortfolio
        return H216FivePortfolio()
    if players == 6:
        from h196_bidirectional_six import H196BidirectionalSix
        return H196BidirectionalSix()
    raise ValueError("FOUR/FIVE/SIX one-card STANDARD only")


CHAMPION_EVIDENCE = {
    4: ("H384 now qualified FOUR: H388 two frozen untouched original seven-round 3000-deal holdouts, H262 4604/6000 vs H384 4673/6000, 69 rescues/0 regressions, both blocks positive, exact paired p=3.388131789e-21, independent source+H392 archival tamper audit PASS. H262 H339 legal requalification retained as frozen historical control. Invalid earlier eighth-round H263 rate withdrawn.",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/48527140018"),
    5: ("H216 FIVE multistart exact original-deal Bayesian terminal vs frozen H188, H218 2 x 4000 independent positive, 508 rescues/297 regressions, paired p=9.78423e-14",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47771680051"),
    6: ("H196 bidirectional original-deal Bayesian SIX, H198 2 x 6000 positive, paired p=2.40987385e-5",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47703850947"),
}
