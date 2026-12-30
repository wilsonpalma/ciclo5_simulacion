"""
Modelo: Capa de datos y lógica de negocio para el método de aceptación-rechazo.
"""

from .distributions import (
    target_distribution_1,
    proposed_distribution_1,
    target_distribution_2,
    proposed_distribution_2,
    DistributionPair,
)
from .acceptance_rejection import (
    AcceptanceRejectionResult,
    run_acceptance_rejection,
    run_multiple_simulations,
)

__all__ = [
    "target_distribution_1",
    "proposed_distribution_1",
    "target_distribution_2",
    "proposed_distribution_2",
    "DistributionPair",
    "AcceptanceRejectionResult",
    "run_acceptance_rejection",
    "run_multiple_simulations",
]