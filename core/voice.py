"""Voice assistant facade for spoken feedback and prompt simulation."""

import sys
from typing import Optional


class VoiceAssistant:
    """Lightweight placeholder for a Jarvis-like voice interaction layer."""

    def __init__(self, output_stream: Optional[object] = None):
        self.output_stream = output_stream or sys.stdout

    def speak(self, message: str) -> None:
        """Simulate spoken output by writing to the configured stream."""

        print(f"[Jarvis] {message}", file=self.output_stream)

    def listen(self, prompt: str = "") -> str:
        """Stub for voice recognition (falls back to stdin)."""

        return input(prompt)

