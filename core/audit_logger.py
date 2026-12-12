import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

AUDIT_LOG_PATH = Path(__file__).resolve().parents[1] / "storage" / "data" / "audit_chain.jsonl"


class AuditLogger:
    def __init__(self, log_path: Path = AUDIT_LOG_PATH):
        self.log_path = log_path
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def _get_last_hash(self) -> str:
        if not self.log_path.exists() or self.log_path.stat().st_size == 0:
            return "GENESIS"
        last_line = self.log_path.read_text(encoding="utf-8").strip().splitlines()[-1]
        return json.loads(last_line).get("hash", "GENESIS")

    def log_event(self, session_id: str, domain: str, action: str, metadata: dict | None = None) -> dict:
        prev_hash = self._get_last_hash()
        payload = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "session_id": session_id,
            "domain": domain,
            "action": action,
            "metadata": metadata or {},
            "prev_hash": prev_hash,
        }
        digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
        payload["hash"] = digest

        with self.log_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload) + "\n")
        return payload

    def verify_chain(self) -> bool:
        if not self.log_path.exists() or self.log_path.stat().st_size == 0:
            return True
        prev_hash = "GENESIS"
        for line in self.log_path.read_text(encoding="utf-8").strip().splitlines():
            record = json.loads(line)
            recorded_hash = record.pop("hash")
            if record.get("prev_hash") != prev_hash:
                return False
            recomputed = hashlib.sha256(json.dumps(record, sort_keys=True).encode("utf-8")).hexdigest()
            if recomputed != recorded_hash:
                return False
            prev_hash = recorded_hash
        return True


audit_logger = AuditLogger()