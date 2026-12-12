from pathlib import Path
from core.audit_logger import AuditLogger


def test_audit_chain_integrity(tmp_path: Path):
    logger = AuditLogger(log_path=tmp_path / "audit.jsonl")
    logger.log_event("sess-1", "code", "analyze", {"ok": True})
    logger.log_event("sess-1", "math", "analyze", {"ok": True})
    assert logger.verify_chain() is True