import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from core.config import settings


class SQLiteStorage:
    def __init__(self, db_path: Path = settings.SQLITE_DB_PATH):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _get_conn(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA foreign_keys=ON;")
        return conn

    def _init_db(self) -> None:
        with self._get_conn() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS sessions (
                    session_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS messages (
                    message_id TEXT PRIMARY KEY,
                    session_id TEXT NOT NULL,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    domain TEXT,
                    confidence REAL,
                    scores_json TEXT,
                    router_latency_ms REAL,
                    llm_latency_ms REAL,
                    model_used TEXT,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (session_id) REFERENCES sessions(session_id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS feedback (
                    feedback_id TEXT PRIMARY KEY,
                    message_id TEXT NOT NULL,
                    session_id TEXT NOT NULL,
                    rating INTEGER NOT NULL,
                    comment TEXT,
                    created_at TEXT NOT NULL
                );

                CREATE INDEX IF NOT EXISTS idx_messages_session_time
                ON messages(session_id, created_at);
                """
            )

    def ensure_session(self, session_id: Optional[str] = None, first_prompt: str = "") -> str:
        sid = session_id.strip() if session_id and session_id.strip() else str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        title = (first_prompt[:60] + "...") if len(first_prompt) > 60 else (first_prompt or "Sesi Baru")

        with self._get_conn() as conn:
            existing = conn.execute(
                "SELECT session_id FROM sessions WHERE session_id = ?", (sid,)
            ).fetchone()
            if existing is None:
                conn.execute(
                    "INSERT INTO sessions (session_id, title, created_at, updated_at) VALUES (?, ?, ?, ?)",
                    (sid, title, now, now),
                )
            else:
                conn.execute(
                    "UPDATE sessions SET updated_at = ? WHERE session_id = ?",
                    (now, sid),
                )
        return sid

    def add_message(
        self,
        session_id: str,
        role: str,
        content: str,
        domain: Optional[str] = None,
        confidence: Optional[float] = None,
        scores: Optional[dict] = None,
        router_latency_ms: Optional[float] = None,
        llm_latency_ms: Optional[float] = None,
        model_used: Optional[str] = None,
    ) -> str:
        msg_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        scores_str = json.dumps(scores) if scores is not None else None

        with self._get_conn() as conn:
            conn.execute(
                """
                INSERT INTO messages (
                    message_id, session_id, role, content, domain, confidence,
                    scores_json, router_latency_ms, llm_latency_ms, model_used, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    msg_id,
                    session_id,
                    role,
                    content,
                    domain,
                    confidence,
                    scores_str,
                    router_latency_ms,
                    llm_latency_ms,
                    model_used,
                    now,
                ),
            )
            conn.execute(
                "UPDATE sessions SET updated_at = ? WHERE session_id = ?",
                (now, session_id),
            )
        return msg_id

    def get_session_history(self, session_id: str, limit: int = 20) -> list[dict]:
        with self._get_conn() as conn:
            rows = conn.execute(
                """
                SELECT message_id, role, content, domain, confidence,
                       router_latency_ms, llm_latency_ms, model_used, created_at
                FROM messages
                WHERE session_id = ?
                ORDER BY created_at ASC
                LIMIT ?
                """,
                (session_id, limit),
            ).fetchall()
        return [dict(row) for row in rows]

    def list_sessions(self, limit: int = 30) -> list[dict]:
        with self._get_conn() as conn:
            rows = conn.execute(
                """
                SELECT session_id, title, created_at, updated_at
                FROM sessions
                ORDER BY updated_at DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
        return [dict(row) for row in rows]

    def get_metrics_summary(self) -> dict:
        with self._get_conn() as conn:
            totals = conn.execute(
                """
                SELECT
                    COUNT(*) AS total_responses,
                    ROUND(AVG(router_latency_ms), 2) AS avg_router_ms,
                    ROUND(AVG(llm_latency_ms), 2) AS avg_llm_ms,
                    ROUND(AVG(confidence), 2) AS avg_confidence
                FROM messages
                WHERE role = 'assistant'
                """
            ).fetchone()

            domain_rows = conn.execute(
                """
                SELECT domain, COUNT(*) AS count
                FROM messages
                WHERE role = 'assistant' AND domain IS NOT NULL
                GROUP BY domain
                """
            ).fetchall()

        return {
            "total_responses": totals["total_responses"] or 0,
            "avg_router_latency_ms": totals["avg_router_ms"] or 0.0,
            "avg_llm_latency_ms": totals["avg_llm_ms"] or 0.0,
            "avg_confidence": totals["avg_confidence"] or 0.0,
            "domain_distribution": {row["domain"]: row["count"] for row in domain_rows},
        }

    def save_feedback(
        self,
        message_id: str,
        session_id: str,
        rating: int,
        comment: Optional[str] = None,
    ) -> str:
        fb_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        with self._get_conn() as conn:
            conn.execute(
                """
                INSERT INTO feedback (feedback_id, message_id, session_id, rating, comment, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (fb_id, message_id, session_id, rating, comment, now),
            )
        return fb_id

    def export_feedback_dataset(self, limit: int = 200) -> list[dict]:
        with self._get_conn() as conn:
            rows = conn.execute(
                """
                SELECT
                    f.feedback_id,
                    f.rating,
                    f.comment,
                    f.created_at,
                    m.domain,
                    m.confidence,
                    m.content AS assistant_answer
                FROM feedback f
                JOIN messages m ON f.message_id = m.message_id
                ORDER BY f.created_at DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
        return [dict(row) for row in rows]


sqlite_storage = SQLiteStorage()