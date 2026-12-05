"""Current reproducible computational STANDARD champions, one card per player.

This module intentionally differs from historical base-policy registries, which
must remain unchanged for their original posterior and benchmark experiments.

Do not reinterpret these computational policies as simple human instructions.
Each strategy only sees (own_hand, target, attributed_history, seat, rng).
"""
from dual_late_four import DualLateFour
from late_four_specialist import reference_four
from public_team_five import PublicTeamFive
from policy_conditioned_posterior import actual_shield


def champion_standard(players):
    """Return independently held-out champion for exact STANDARD player count."""
    if players == 4:
        return DualLateFour(reference_four(), 1)
    if players == 5:
        return PublicTeamFive("best", 3, "shield")
    if players == 6:
        return actual_shield(6)
    raise ValueError("champions exist only for FOUR/FIVE/SIX one-card STANDARD")


CHAMPION_EVIDENCE = {
    4: ("DualLateFour first1",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47462030193"),
    5: ("PublicTeamFive best3/shield",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47504007072"),
    6: ("protected shield",
        "https://github.com/udeudeude/solving-count-to-10/actions/runs/47446388366"),
}
