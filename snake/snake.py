"""贪吃蛇 — 入口脚本。"""

from __future__ import annotations

import sys

import pygame

from game import SnakeGame
from settings import Settings


def main() -> None:
    pygame.init()
    try:
        game = SnakeGame(Settings())
        game.run()
    finally:
        pygame.quit()
        sys.exit()


if __name__ == '__main__':
    main()
