from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class Settings:
    def __init__(self, config_path: Path | None = None) -> None:
        path = config_path or Path(__file__).parent / 'config.json'
        data = self._load_config(path)
        self._apply(data)

    def _load_config(self, path: Path) -> dict[str, Any]:
        if not path.exists():
            return {}
        with path.open(encoding='utf-8') as f:
            return json.load(f)

    def _apply(self, data: dict[str, Any]) -> None:
        self.screen_width: int = data.get('screen_width', 640)
        self.screen_height: int = data.get('screen_height', 480)
        self.grid_size: int = data.get('grid_size', 20)
        self.fps: int = data.get('fps', 12)
        self.bg_color: tuple[int, int, int] = tuple(data.get('bg_color', [18, 18, 24]))
        self.grid_color: tuple[int, int, int] = tuple(data.get('grid_color', [32, 32, 42]))
        self.snake_color: tuple[int, int, int] = tuple(data.get('snake_color', [80, 200, 120]))
        self.snake_head_color: tuple[int, int, int] = tuple(
            data.get('snake_head_color', [120, 240, 160])
        )
        self.food_color: tuple[int, int, int] = tuple(data.get('food_color', [240, 90, 90]))
        self.text_color: tuple[int, int, int] = tuple(data.get('text_color', [220, 220, 230]))
        self.accent_color: tuple[int, int, int] = tuple(data.get('accent_color', [255, 200, 80]))

    @property
    def cols(self) -> int:
        return self.screen_width // self.grid_size

    @property
    def rows(self) -> int:
        return self.screen_height // self.grid_size
