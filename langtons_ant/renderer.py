"""Pygame rendering for the simulation."""

import math
import pygame

from .settings import (
    ANT_COLOR,
    BACKGROUND,
    BLACK_CELL,
    GRID_COLOR,
    OUTSIDE_WALLS,
    STATUS_BACKGROUND,
    WRAP_SIZE,
)


class Renderer:
    def __init__(self, font):
        self.font = font

    def draw(self, screen, ant, camera, speed, running, grid, follow):
        width, height = screen.get_size()
        size = camera.cell_size
        ox, oy = camera.screen_origin((width, height))
        screen_rect = screen.get_rect()

        def cell_rect(x, y):
            return pygame.Rect(ox + x * size, oy + y * size, size, size)

        if ant.wrap:
            screen.fill(OUTSIDE_WALLS)
            area = pygame.Rect(ox, oy, WRAP_SIZE[0] * size, WRAP_SIZE[1] * size)
            screen.fill(BACKGROUND, area)
        else:
            area = screen_rect
            screen.fill(BACKGROUND)

        for x, y in ant.black:
            rect = cell_rect(x, y)
            if rect.colliderect(screen_rect):
                screen.fill(BLACK_CELL, rect)

        screen.fill(ANT_COLOR, cell_rect(ant.x, ant.y))

        if grid and size >= 4:
            visible = area.clip(screen_rect)
            first_x = ox + math.ceil((visible.left - ox) / size) * size
            first_y = oy + math.ceil((visible.top - oy) / size) * size
            for px in range(first_x, visible.right + 1, size):
                pygame.draw.line(screen, GRID_COLOR, (px, visible.top), (px, visible.bottom))
            for py in range(first_y, visible.bottom + 1, size):
                pygame.draw.line(screen, GRID_COLOR, (visible.left, py), (visible.right, py))

        status = (
            f"step {ant.steps}  speed {speed}  "
            f"{'wrap' if ant.wrap else 'infinite'}  "
            f"{'running' if running else 'paused'}"
            f"{'  following' if follow else ''}"
        )
        screen.blit(self.font.render(status, True, "black", STATUS_BACKGROUND), (8, 8))
