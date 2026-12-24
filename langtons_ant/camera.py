
"""Camera position, panning, zooming, and smooth follow behavior."""

import math

from .settings import INITIAL_CELL_SIZE, MAX_CELL_SIZE, MIN_CELL_SIZE


class Camera:
    def __init__(self):
        self.x = 0.5
        self.y = 0.5
        self.cell_size = INITIAL_CELL_SIZE

        self.previous_ant_position = None
        self.direction_x = 0.0
        self.direction_y = 0.0

        self.lookahead = 1.5
        self.follow_response = 7.5
        self.direction_response = 2.0

        # Ant stays within 70% of the screen's width and height.
        self.safe_area_ratio = 0.35

    def center_on_ant(self, ant):
        """Instantly center the camera on the ant."""
        self.x = ant.x + 0.5
        self.y = ant.y + 0.5

        self.previous_ant_position = (ant.x, ant.y)
        self.direction_x = 0.0
        self.direction_y = 0.0

    def follow_ant(self, ant, delta_time, screen_size):
        """Smoothly follow the ant while keeping it inside a safe screen area."""

        if ant.wrap:
            self.center_on_ant(ant)
            return

        if self.previous_ant_position is None:
            self.previous_ant_position = (ant.x, ant.y)

        previous_x, previous_y = self.previous_ant_position

        dx = ant.x - previous_x
        dy = ant.y - previous_y

        self.previous_ant_position = (ant.x, ant.y)

        distance = math.hypot(dx, dy)

        if distance > 0:
            target_dx = dx / distance
            target_dy = dy / distance

            alpha = 1.0 - math.exp(
                -self.direction_response * delta_time
            )

            self.direction_x += (target_dx - self.direction_x) * alpha
            self.direction_y += (target_dy - self.direction_y) * alpha

        direction_length = math.hypot(
            self.direction_x,
            self.direction_y,
        )

        if direction_length > 0.001:
            direction_x = self.direction_x / direction_length
            direction_y = self.direction_y / direction_length
        else:
            direction_x = 0.0
            direction_y = 0.0

        target_x = ant.x + 0.5 + direction_x * self.lookahead
        target_y = ant.y + 0.5 + direction_y * self.lookahead

        alpha = 1.0 - math.exp(
            -self.follow_response * delta_time
        )

        self.x += (target_x - self.x) * alpha
        self.y += (target_y - self.y) * alpha

        # Safety boundary: correct the camera if the ant gets too close
        # to the edge of the visible screen.
        screen_width, screen_height = screen_size

        safe_x = (
            screen_width / (2 * self.cell_size)
        ) * self.safe_area_ratio

        safe_y = (
            screen_height / (2 * self.cell_size)
        ) * self.safe_area_ratio

        ant_center_x = ant.x + 0.5
        ant_center_y = ant.y + 0.5

        offset_x = ant_center_x - self.x
        offset_y = ant_center_y - self.y

        if abs(offset_x) > safe_x:
            self.x = ant_center_x - math.copysign(safe_x, offset_x)

        if abs(offset_y) > safe_y:
            self.y = ant_center_y - math.copysign(safe_y, offset_y)

    def pan(self, dx_pixels, dy_pixels):
        self.x -= dx_pixels / self.cell_size
        self.y -= dy_pixels / self.cell_size

    def zoom(self, wheel_y):
        self.cell_size = max(
            MIN_CELL_SIZE,
            min(
                MAX_CELL_SIZE,
                self.cell_size + wheel_y * max(1, self.cell_size // 8),
            ),
        )

    def screen_origin(self, screen_size):
        width, height = screen_size

        ox = round(width / 2 - self.x * self.cell_size)
        oy = round(height / 2 - self.y * self.cell_size)

        return ox, oy
