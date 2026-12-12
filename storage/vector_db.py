import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

import lancedb
from sentence_transformers import SentenceTransformer

from core.config import settings

EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "BAAI/bge-small-en-v1.5").strip()


class VectorMemoryStore:
    """Menyimpan dan mencari memori semantik percakapan di LanceDB."""

    def __init__(self, db_uri: Path = settings.LANCEDB_DIR):
        self.db_uri = db_uri
        self.db_uri.mkdir(parents=True, exist_ok=True)
        self.db = lancedb.connect(str(self.db_uri))
        self.table_name = "nalar_memory"
        self._embedder: Optional[SentenceTransformer] = None

    @property
    def embedder(self) -> SentenceTransformer:
        if self._embedder is None:
            self._embedder = SentenceTransformer(EMBEDDING_MODEL_NAME, device="cpu")
        return self._embedder

    def _encode(self, text: str) -> list[float]:
        vec = self.embedder.encode(text, normalize_embeddings=True)
        return vec.tolist()

    def add_memory(self, session_id: str, domain: str, prompt: str, answer: str) -> None:
        combined_text = f"[{domain.upper()}] Q: {prompt}\nA: {answer[:1000]}"
        record = [
            {
                "vector": self._encode(combined_text),
                "session_id": session_id,
                "domain": domain,
                "prompt": prompt,
                "summary": combined_text,
                "created_at": datetime.now(timezone.utc).isoformat(),
            }
        ]

        if self.table_name in self.db.table_names():
            table = self.db.open_table(self.table_name)
            table.add(record)
        else:
            self.db.create_table(self.table_name, data=record)

    def search_relevant(self, query: str, top_k: int = 3, session_id: Optional[str] = None) -> str:
        if self.table_name not in self.db.table_names():
            return ""

        table = self.db.open_table(self.table_name)
        query_vec = self._encode(query)
        search_builder = table.search(query_vec).limit(top_k)

        if session_id:
            safe_sid = session_id.replace("'", "''")
            search_builder = search_builder.where(f"session_id = '{safe_sid}'")

        results = search_builder.to_list()
        if not results:
            return ""

        snippets = [
            f"- ({item.get('domain', 'general')}) {item.get('summary', '')}"
            for item in results
            if item.get("_distance", 1.0) < 0.85
        ]
        return "\n".join(snippets)


vector_memory = VectorMemoryStore()