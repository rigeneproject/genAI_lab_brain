"""Candidate discovery operators under pilot evaluation in `CYCLE-001`."""

from dataclasses import dataclass
from typing import Dict
from lab.types import Seat


@dataclass(frozen=True)
class OperatorSpec:
    code: str
    name: str
    prompt_directive: str


CANDIDATE_OPERATORS: Dict[str, OperatorSpec] = {
    "HG1": OperatorSpec(
        code="HG1",
        name="Symbolic Law Search",
        prompt_directive="Search symbolic functional modifications of h0 over the declared grammar.",
    ),
    "HG4": OperatorSpec(
        code="HG4",
        name="Anomaly Residual Regime Ranking",
        prompt_directive="Rank residuals of h0 across parameter space to isolate the breakdown regime.",
    ),
    "HG5": OperatorSpec(
        code="HG5",
        name="Dimensional Analysis & Representation Change",
        prompt_directive="Apply Buckingham-Pi dimensional analysis to extract dimensionless groups and characteristic scales.",
    ),
    "HG6": OperatorSpec(
        code="HG6",
        name="Asymptotic Unification",
        prompt_directive="Seek a minimal formula recovering two limiting regimes as special cases.",
    ),
}


def build_seat_instruction(seat: Seat, operator_codes: tuple[str, ...]) -> str:
    directives = " ".join(CANDIDATE_OPERATORS[c].prompt_directive for c in operator_codes)
    return f"[Seat={seat.seat_id} | Lens={seat.discipline} | Role={seat.function}] {directives}"
