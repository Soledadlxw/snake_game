from __future__ import annotations

import random
from enum import Enum, auto

import pygame

from highscore import HighScore
from settings import Settings


class Direction(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()


OPPOSITE = {
    Direction.UP: Direction.DOWN,
    Direction.DOWN: Direction.UP,
    Direction.LEFT: Direction.RIGHT,
    Direction.RIGHT: Direction.LEFT,
}

DELTA = {
    Direction.UP: (0, -1),
    Direction.DOWN: (0, 1),
    Direction.LEFT: (-1, 0),
    Direction.RIGHT: (1, 0),
}


class GameState(Enum):
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()


class SnakeGame:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.highscore = HighScore()
        self.screen = pygame.display.set_mode(
            (settings.screen_width, settings.screen_height)
        )
        pygame.display.set_caption('贪吃蛇')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('pingfang sc, microsoft yahei, sans-serif', 22)
        self.title_font = pygame.font.SysFont('pingfang sc, microsoft yahei, sans-serif', 36)
        self.reset()

    def reset(self) -> None:
        mid_col = self.settings.cols // 2
        mid_row = self.settings.rows // 2
        self.snake: list[tuple[int, int]] = [
            (mid_col, mid_row),
            (mid_col - 1, mid_row),
            (mid_col - 2, mid_row),
        ]
        self.direction = Direction.RIGHT
        self.pending_direction: Direction | None = None
        self.score = 0
        self.state = GameState.PLAYING
        self._spawn_food()

    def _spawn_food(self) -> None:
        occupied = set(self.snake)
        cells = [
            (col, row)
            for col in range(self.settings.cols)
            for row in range(self.settings.rows)
            if (col, row) not in occupied
        ]
        self.food = random.choice(cells)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type != pygame.KEYDOWN:
            return

        if event.key in (pygame.K_UP, pygame.K_w):
            self._queue_direction(Direction.UP)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self._queue_direction(Direction.DOWN)
        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self._queue_direction(Direction.LEFT)
        elif event.key in (pygame.K_RIGHT, pygame.K_d):
            self._queue_direction(Direction.RIGHT)
        elif event.key == pygame.K_p:
            if self.state == GameState.PLAYING:
                self.state = GameState.PAUSED
            elif self.state == GameState.PAUSED:
                self.state = GameState.PLAYING
        elif event.key == pygame.K_r and self.state == GameState.GAME_OVER:
            self.reset()
        elif event.key == pygame.K_ESCAPE:
            pygame.event.post(pygame.event.Event(pygame.QUIT))

    def _queue_direction(self, direction: Direction) -> None:
        current = self.pending_direction or self.direction
        if direction == OPPOSITE[current]:
            return
        self.pending_direction = direction

    def update(self) -> None:
        if self.state != GameState.PLAYING:
            return

        if self.pending_direction is not None:
            self.direction = self.pending_direction
            self.pending_direction = None

        head_col, head_row = self.snake[0]
        dx, dy = DELTA[self.direction]
        new_head = (head_col + dx, head_row + dy)

        if self._hits_wall(new_head) or self._hits_body(new_head):
            self.state = GameState.GAME_OVER
            self.highscore.update(self.score)
            return

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 10
            self._spawn_food()
        else:
            self.snake.pop()

    def _hits_wall(self, cell: tuple[int, int]) -> bool:
        col, row = cell
        return (
            col < 0
            or col >= self.settings.cols
            or row < 0
            or row >= self.settings.rows
        )

    def _hits_body(self, cell: tuple[int, int]) -> bool:
        return cell in self.snake

    def draw(self) -> None:
        self.screen.fill(self.settings.bg_color)
        self._draw_grid()
        self._draw_food()
        self._draw_snake()
        self._draw_hud()

        if self.state == GameState.PAUSED:
            self._draw_overlay('暂停', '按 P 继续')
        elif self.state == GameState.GAME_OVER:
            self._draw_overlay('游戏结束', '按 R 重新开始')

        pygame.display.flip()

    def _draw_grid(self) -> None:
        size = self.settings.grid_size
        for col in range(self.settings.cols):
            x = col * size
            pygame.draw.line(
                self.screen, self.settings.grid_color, (x, 0), (x, self.settings.screen_height)
            )
        for row in range(self.settings.rows):
            y = row * size
            pygame.draw.line(
                self.screen, self.settings.grid_color, (0, y), (self.settings.screen_width, y)
            )

    def _draw_snake(self) -> None:
        size = self.settings.grid_size
        padding = 2
        for index, (col, row) in enumerate(self.snake):
            rect = pygame.Rect(
                col * size + padding,
                row * size + padding,
                size - padding * 2,
                size - padding * 2,
            )
            color = self.settings.snake_head_color if index == 0 else self.settings.snake_color
            pygame.draw.rect(self.screen, color, rect, border_radius=4)

    def _draw_food(self) -> None:
        size = self.settings.grid_size
        col, row = self.food
        center = (col * size + size // 2, row * size + size // 2)
        pygame.draw.circle(self.screen, self.settings.food_color, center, size // 2 - 3)

    def _draw_hud(self) -> None:
        score_text = self.font.render(f'得分: {self.score}', True, self.settings.text_color)
        best_text = self.font.render(
            f'最高: {self.highscore.score}', True, self.settings.accent_color
        )
        self.screen.blit(score_text, (12, 8))
        self.screen.blit(best_text, (self.settings.screen_width - best_text.get_width() - 12, 8))

    def _draw_overlay(self, title: str, subtitle: str) -> None:
        overlay = pygame.Surface(
            (self.settings.screen_width, self.settings.screen_height), pygame.SRCALPHA
        )
        overlay.fill((0, 0, 0, 160))
        self.screen.blit(overlay, (0, 0))

        title_surface = self.title_font.render(title, True, self.settings.accent_color)
        subtitle_surface = self.font.render(subtitle, True, self.settings.text_color)
        title_rect = title_surface.get_rect(
            center=(self.settings.screen_width // 2, self.settings.screen_height // 2 - 20)
        )
        subtitle_rect = subtitle_surface.get_rect(
            center=(self.settings.screen_width // 2, self.settings.screen_height // 2 + 24)
        )
        self.screen.blit(title_surface, title_rect)
        self.screen.blit(subtitle_surface, subtitle_rect)

    def run(self) -> None:
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    self.handle_event(event)

            self.update()
            self.draw()
            self.clock.tick(self.settings.fps)
