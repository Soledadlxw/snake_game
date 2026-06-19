from __future__ import annotations

import json
from pathlib import Path


class HighScore:
    def __init__(self, path: Path | None = None) -> None:
        self._path = path or Path(__file__).parent / 'highscore.json'
        self.score = self._load()

    def _load(self) -> int:
        if not self._path.exists():
            return 0
        try:
            with self._path.open(encoding='utf-8') as f:
                data = json.load(f)
            return int(data.get('high_score', 0))
        except (json.JSONDecodeError, OSError, TypeError, ValueError):
            return 0

    def update(self, score: int) -> bool:
        if score <= self.score:
            return False
        self.score = score
        with self._path.open('w', encoding='utf-8') as f:
            json.dump({'high_score': self.score}, f, indent=2)
        return True
