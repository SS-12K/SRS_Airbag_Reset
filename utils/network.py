"""Networking utilities (mocked for offline development)."""

from typing import List


MOCK_REMOTE_UPDATES = [
    "Оновлено алгоритм кодування для нових моделей X-серії",
    "Покращено безпеку доступу до діагностичних блоків",
    "Додано інструкції для голосових шаблонів англійською та українською",
]


def fetch_remote_knowledge() -> List[str]:
    """Return a mocked list of knowledge snippets simulating an online fetch."""

    return MOCK_REMOTE_UPDATES.copy()

