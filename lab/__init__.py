"""
Shared laboratory runtime (`lab/`).
Per Founding Specification §10, untrusted modules in `core/` and `candidates/`
may import ONLY from `lab/` and standard pure-math types, never from `evals/`.
"""

from .types import (
    Seat,
    HypothesisRecord,
    Epigenome,
    EnvelopeConfig,
    LabState,
)
from .budget import BudgetMeter, BudgetExceededError, StopFlagTriggeredError
from .record_store import RecordStore
from .state import (
    boltzmann_weights,
    update_routing_matrix,
    project_epigenome,
    effective_independent_judgements,
    eigen_verification_floor,
    multidisciplinary_success_rates,
)
from .sequential import (
    challenger_incumbent_eprocess,
    alpha_spending_p_series,
    AlphaInvestingStream,
    CalibratedThresholdout,
    verify_provider_canary_fingerprint,
)

__all__ = [
    "Seat",
    "HypothesisRecord",
    "Epigenome",
    "EnvelopeConfig",
    "LabState",
    "BudgetMeter",
    "BudgetExceededError",
    "StopFlagTriggeredError",
    "RecordStore",
    "boltzmann_weights",
    "update_routing_matrix",
    "project_epigenome",
    "effective_independent_judgements",
    "eigen_verification_floor",
    "multidisciplinary_success_rates",
    "challenger_incumbent_eprocess",
    "alpha_spending_p_series",
    "AlphaInvestingStream",
    "CalibratedThresholdout",
    "verify_provider_canary_fingerprint",
]
