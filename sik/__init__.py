"""SPEACE Integration Kernel (SIK) — reference implementation of charter draft v0.1.

See `docs/SPEACE Integration Kernel and interconnection charter — draft v0.1.md`.
"""

from .belief import BeliefChannel, BeliefStore, kl_divergence
from .crypto import sign, verify
from .kernel import Kernel, SIKError
from .ledger import Ledger
from .policy import DEFAULT_MATRIX, RESOURCES, Cell, TrustPolicy
from .registry import NodeRegistry, RegistryError
from .types import Capability, Function, Node, NodeStatus, Provenance, SelfRecord

__all__ = [
    "BeliefChannel", "BeliefStore", "Capability", "Cell", "DEFAULT_MATRIX", "Function", "Kernel",
    "Ledger", "Node", "NodeRegistry", "NodeStatus", "Provenance", "RESOURCES", "RegistryError",
    "SIKError", "SelfRecord", "TrustPolicy", "kl_divergence", "sign", "verify",
]
