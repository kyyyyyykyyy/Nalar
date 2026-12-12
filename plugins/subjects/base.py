from abc import ABC, abstractmethod


class BaseSubjectPlugin(ABC):
    domain: str = "general"

    @abstractmethod
    def analyze(self, content: str) -> dict:
        raise NotImplementedError