"""Camera position, panning, zooming, and smooth follow behavior."""

import math

from .settings import (
    CAMERA_SMOOTHING,
    FOLLOW_LEAD,
    INITIAL_CELL_SIZE,
    TARGET_SMOOTHING,
    ZOOM_LEVELS,
)


class Camera:
    def __init__(self):
        self.x = 0.5
        self.y = 0.5
        self.zoom_index = ZOOM_LEVELS.index(INITIAL_CELL_SIZE)
        self.cell_size = ZOOM_LEVELS[self.zoom_index]

        self.target_smoothing = TARGET_SMOOTHING
        self.camera_smoothing = CAMERA_SMOOTHING
        self.follow_lead = FOLLOW_LEAD

        self.reset_follow()

    def reset_follow(self):
        """Clear the smoothed positions used by follow mode."""
        self.target = None
        self.trend = None

    def center_on_ant(self, ant):
        """Instantly center the camera on the ant and reset follow state."""
        self.x = ant.x + 0.5
        self.y = ant.y + 0.5
        self.reset_follow()

    def follow_ant(self, ant, delta_time):
        """Ease the camera after a smoothed copy of the ant's position."""
        ant_x, ant_y = ant.x + 0.5, ant.y + 0.5

        # Start from the current view, so turning follow on never jumps.
        if self.target is None or self.trend is None:
            self.target = (self.x, self.y)
            self.trend = (self.x, self.y)

        # Smooth the ant's position twice to filter out its wiggling.
        a = 1.0 - math.exp(-delta_time / self.target_smoothing)
        tx = self.target[0] + (ant_x - self.target[0]) * a
        ty = self.target[1] + (ant_y - self.target[1]) * a
        self.target = (tx, ty)

        sx = self.trend[0] + (tx - self.trend[0]) * a
        sy = self.trend[1] + (ty - self.trend[1]) * a
        self.trend = (sx, sy)

        # The gap between the two shows which way the ant is travelling.
        # Aim ahead by that much to compensate for smoothing lag.
        # Disable prediction in wrap mode, where edge crossings look like
        # unusually large movements.
        lead = 0.0 if ant.wrap else self.follow_lead
        goal_x = tx + (tx - sx) * lead
        goal_y = ty + (ty - sy) * lead

        # Ease the camera, so it starts and stops gently.
        b = 1.0 - math.exp(-delta_time / self.camera_smoothing)
        self.x += (goal_x - self.x) * b
        self.y += (goal_y - self.y) * b

    def pan(self, dx_pixels, dy_pixels):
        self.x -= dx_pixels / self.cell_size
        self.y -= dy_pixels / self.cell_size

    def zoom(self, wheel_y):
        if wheel_y > 0:
            self.zoom_index = min(self.zoom_index + 1, len(ZOOM_LEVELS) - 1)
        elif wheel_y < 0:
            self.zoom_index = max(self.zoom_index - 1, 0)
        self.cell_size = ZOOM_LEVELS[self.zoom_index]

    def screen_origin(self, screen_size):
        width, height = screen_size

        ox = round(width / 2 - self.x * self.cell_size)
        oy = round(height / 2 - self.y * self.cell_size)

        return ox, oy
