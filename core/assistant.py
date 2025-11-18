from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional

from models.vehicle import VehicleProfile
from utils.network import fetch_remote_knowledge
from utils.storage import KnowledgeStore
from core.voice import VoiceAssistant


@dataclass
class CommandResult:
    """Represents the outcome of processing a single command."""

    success: bool
    message: str
    metadata: Dict[str, str] = field(default_factory=dict)


class BMWCodingAssistant:
    """High-level coordinator for the AI-enabled BMW coding assistant."""

    def __init__(self, store: Optional[KnowledgeStore] = None):
        self.store = store or KnowledgeStore()
        self.voice = VoiceAssistant()
        self.vehicles: Dict[str, VehicleProfile] = {}

    def register_vehicle(self, profile: VehicleProfile) -> None:
        """Register a vehicle profile so the assistant can target operations."""

        key = profile.identifier
        self.vehicles[key] = profile
        self.store.append_log(f"Registered vehicle {profile}")

    def list_vehicles(self) -> List[VehicleProfile]:
        """Return all known vehicle profiles."""

        return list(self.vehicles.values())

    def process_voice_command(self, text: str) -> CommandResult:
        """Interpret a voice (or text) command and route to the right operation."""

        normalized = text.lower().strip()
        if not normalized:
            return CommandResult(False, "Команда не розпізнана.")

        if "додай авто" in normalized or "додати авто" in normalized:
            return CommandResult(
                False,
                "Для додавання авто використайте меню або параметр CLI `add-vehicle`.",
            )

        if "оновлення" in normalized or "update" in normalized:
            fetched = self.download_remote_updates()
            return CommandResult(True, f"Завантажено оновлень: {len(fetched)}")

        if "навчи" in normalized or "learn" in normalized:
            learned = self.learn_from_feedback(normalized)
            return CommandResult(True, f"Додано нове знання: {learned}")

        suggestions = self.store.search_knowledge(normalized)
        if suggestions:
            return CommandResult(
                True,
                "; ".join(suggestions),
                metadata={"matches": ", ".join(suggestions)},
            )

        self.store.append_log(f"Невідома команда: {text}")
        return CommandResult(False, "Невідома команда. Спробуйте інакше сформулювати.")

    def learn_from_feedback(self, phrase: str) -> str:
        """Simulate online learning by recording the phrase in the knowledge base."""

        self.store.add_knowledge(phrase)
        return phrase

    def download_remote_updates(self) -> List[str]:
        """Fetch updated knowledge from a remote source and store it locally."""

        updates = fetch_remote_knowledge()
        for update in updates:
            self.store.add_knowledge(update)
        self.store.append_log(f"Завантажено {len(updates)} оновлень через інтернет")
        return updates

    def speak(self, message: str) -> None:
        """Use the voice assistant to deliver a message back to the user."""

        self.voice.speak(message)
        self.store.append_log(f"Assistant said: {message}")

