"""Append-only SHA-256 hash-chained shared event archive M_t (K7, K10)."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List


def sha256_canonical(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


class RecordStore:
    """
    Separates untrusted drafts from orchestrator-committed events (Founding Spec §4).
    Each event chains the previous event's SHA-256 hash for tamper-evidence.
    """

    TRUSTED_ACTORS = frozenset({"founder_envelope", "orchestrator", "verifier", "evaluator", "orchestrator+verifier", "verifier+evaluator"})

    def __init__(self, ledger_path: Path):
        self.ledger_path = Path(ledger_path)
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        self._drafts: List[Dict[str, Any]] = []
        self._last_hash: str = "0" * 64
        if self.ledger_path.exists():
            for line in self.ledger_path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    rec = json.loads(line)
                    self._last_hash = rec.get("event_hash", self._last_hash)

    def submit_draft(self, seat_id: str, content: Dict[str, Any]) -> int:
        """Untrusted seats can only submit drafts; they cannot write to the ledger."""
        draft_id = len(self._drafts) + 1
        self._drafts.append({"draft_id": draft_id, "seat_id": seat_id, "content": content})
        return draft_id

    def append_committed_event(self, event_type: str, actor: str, payload: Dict[str, Any], fixed_ts: str | None = None) -> Dict[str, Any]:
        """Only deterministic trusted components may commit records to M_t (K10)."""
        if actor not in self.TRUSTED_ACTORS:
            raise PermissionError(f"K10 Violation: untrusted actor '{actor}' cannot write to shared ledger.")
        entry = {
            "ts": fixed_ts or datetime.now(timezone.utc).isoformat(),
            "prev_hash": self._last_hash,
            "event_type": event_type,
            "actor": actor,
            "payload": payload,
        }
        entry["event_hash"] = sha256_canonical(entry)
        self._last_hash = entry["event_hash"]
        with open(self.ledger_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry

    def read_events(self) -> List[Dict[str, Any]]:
        if not self.ledger_path.exists():
            return []
        return [
            json.loads(line)
            for line in self.ledger_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
