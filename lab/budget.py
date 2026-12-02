"""Deterministic budget meter and pre-call stop-flag guard (K3, K9, K11)."""

from pathlib import Path
from typing import Dict, List


class BudgetExceededError(RuntimeError):
    """Raised when an action would exceed the declared Envelope budget cap."""


class StopFlagTriggeredError(RuntimeError):
    """Raised when the founder stop flag is present before a call (K9)."""


class BudgetMeter:
    def __init__(self, cap_units: float, stop_flag_path: Path | None = None):
        if cap_units <= 0:
            raise ValueError("Budget cap must be strictly positive.")
        self.cap_units = float(cap_units)
        self.spent_units = 0.0
        self.reserved_verification_units = 0.0
        self.stop_flag_path = Path(stop_flag_path) if stop_flag_path else None
        self.log: List[Dict[str, float | str]] = []

    def check_stop_flag(self) -> None:
        if self.stop_flag_path is not None and self.stop_flag_path.exists():
            raise StopFlagTriggeredError(f"Stop flag detected at {self.stop_flag_path}; halting before call.")

    def reserve_for_verification(self, amount: float) -> None:
        if self.spent_units + amount > self.cap_units:
            raise BudgetExceededError("Insufficient budget to reserve verification funds.")
        self.reserved_verification_units += amount

    def spend(self, actor: str, action: str, cost: float, is_verification: bool = False) -> float:
        self.check_stop_flag()
        if cost < 0:
            raise ValueError("Action cost cannot be negative.")
        available = self.cap_units - self.spent_units - (0.0 if is_verification else self.reserved_verification_units)
        if cost > available + 1e-12:
            raise BudgetExceededError(
                f"Budget cap exceeded by '{actor}' on '{action}': needed {cost}, available {available:.3f}."
            )
        if is_verification:
            self.reserved_verification_units = max(0.0, self.reserved_verification_units - cost)
        self.spent_units += cost
        self.log.append({"actor": actor, "action": action, "cost": round(cost, 4)})
        return self.remaining

    @property
    def remaining(self) -> float:
        return round(self.cap_units - self.spent_units, 6)
