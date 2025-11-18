"""Simple in-memory knowledge storage for the coding assistant."""

from typing import List


class KnowledgeStore:
    def __init__(self) -> None:
        self.knowledge: List[str] = []
        self.log: List[str] = []

    def add_knowledge(self, entry: str) -> None:
        trimmed = entry.strip()
        if trimmed and trimmed not in self.knowledge:
            self.knowledge.append(trimmed)
            self.append_log(f"Knowledge added: {trimmed}")

    def search_knowledge(self, query: str) -> List[str]:
        normalized = query.lower().strip()
        return [k for k in self.knowledge if normalized in k.lower()]

    def append_log(self, record: str) -> None:
        self.log.append(record)

    def history(self) -> List[str]:
        return self.log.copy()

