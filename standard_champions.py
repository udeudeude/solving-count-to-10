"""Reproducible computational STANDARD champions (one card per active player).

For experiment reproducibility, baseline_standard preserves the unguarded
policies used in earlier tests. champion_standard returns the latest policies
validated on independent untouched physical-deal holdouts.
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


def champion_standard(players):
    """Latest champion on untouched, paired, original-engine STANDARD deals."""
    if players == 4:
        from h128_four_true_prior import CorrectedFourTeam
        return CorrectedFourTeam(2, "initial")
    if players == 5:
        from h141_selfconsistent_five import H141TrueOpeningFive
        return H141TrueOpeningFive("last", 5000, 2)
    if players == 6:
        from h122_physical_posterior_six import CorrectedTeamSix
        return CorrectedTeamSix(10000, False, 2)
    raise ValueError("FOUR/FIVE/SIX one-card STANDARD only")


CHAMPION_EVIDENCE = {
    4: ("H129 corrected original-deal public team FOUR (2 x 4000)",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47577426468"),
    5: ("H141 last-copy + self-consistent true-deal posterior (H142 2 x 2000)",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47603323181"),
    6: ("H126 corrected original-deal posterior team SIX (2 x 2000)",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47565912098"),
}
