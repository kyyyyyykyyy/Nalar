from core.reasoning_engine import ReasoningEngine, reasoning_engine
from storage.sqlite_db import SQLiteStorage, sqlite_storage
from storage.vector_db import VectorMemory, vector_memory


def get_sqlite_storage() -> SQLiteStorage:
    return sqlite_storage


def get_vector_memory() -> VectorMemory:
    return vector_memory


def get_reasoning_engine() -> ReasoningEngine:
    return reasoning_engine