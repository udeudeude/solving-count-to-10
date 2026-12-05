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


def champion_standard(players):
    """Latest champion on untouched, paired, original-engine STANDARD deals."""
    if players == 4:
        from anonymous_terminal_standard import AnonymousTerminal
        return AnonymousTerminal(4, pre_h110_four(), "all", 0, True)
    if players == 6:
        from anonymous_terminal_standard import AnonymousTerminal
        return AnonymousTerminal(6, pre_h116_six(), "all", 0, True)
    return baseline_standard(players)


CHAMPION_EVIDENCE = {
    4: ("H110 zero-support protected FrontierRiskTax (H97)",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47541722771"),
    5: ("PublicTeamFive best3/shield",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47504007072"),
    6: ("H116 zero-support protected SIX shield (verified 2 x 6000)",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47547826808"),
}
