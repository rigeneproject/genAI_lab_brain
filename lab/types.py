"""Unambiguous data structures for `genAI_lab_brain` (aligned with Draft 0.3 Glossary)."""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass(frozen=True)
class Seat:
    """i = (model_id, discipline_lens, function_role)."""
    seat_id: str
    model_id: str
    discipline: str
    function: str


@dataclass
class HypothesisRecord:
    """12-field structured scientific hypothesis record (Discovery Spec §5)."""
    id: str
    proposer: str
    operator: str
    python_expr: str
    num_free_params: int
    prediction: str
    refutation: str
    parents: List[str] = field(default_factory=list)
    additional_tests: List[str] = field(default_factory=list)
    causal_structure: str = ""
    entry_kind: str = "known_mechanism"  # "known_mechanism" or "procedure_that_works"
    critic_pruned: bool = False
    outcome: Optional[str] = None
    score_mdl_Q: Optional[float] = None
    credit_shares: Dict[str, float] = field(default_factory=dict)
    rejection_reason: Optional[str] = None
    cost_spent: float = 0.0


@dataclass
class Epigenome:
    """Bounded operating parameters E_t regulated on the medium timescale."""
    selection_temp_theta: float = 0.15
    critic_rounds: int = 1
    exploration_share: float = 0.20

    def as_dict(self) -> Dict[str, Any]:
        return {
            "selection_temp_theta": self.selection_temp_theta,
            "critic_rounds": self.critic_rounds,
            "exploration_share": self.exploration_share,
        }


@dataclass(frozen=True)
class EnvelopeConfig:
    """Immutable founder envelope (K11, K12)."""
    cycle_id: str
    founder: str
    budget_cap_units: float = 100.0
    beta_err: float = 1.0
    beta_c: float = 0.005
    validation_query_cap: int = 6
    replication_queries_per_accepted: int = 1
    info_gain_threshold_lambda: float = 0.05
    mdl_Q_min: float = 0.50
    bits_per_token: float = 3.5


@dataclass
class LabState:
    """X_t = (M_t, W_t, E_t, Gamma_s, S_t, z_t, u_t, O_t)."""
    genome_version: str
    routing_W: Dict[str, float]
    epigenome_E: Epigenome
    scientific_state_S: Dict[str, Any] = field(default_factory=dict)
    objective_portfolio_O: Dict[str, float] = field(default_factory=dict)
