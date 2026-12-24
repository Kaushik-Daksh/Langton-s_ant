"""Camera position, panning, zooming, and follow behavior."""

from .settings import INITIAL_CELL_SIZE, MAX_CELL_SIZE, MIN_CELL_SIZE


class Camera:
    def __init__(self):
        self.x = 0.5
        self.y = 0.5
        self.cell_size = INITIAL_CELL_SIZE

    def center_on_ant(self, ant):
        self.x, self.y = ant.x + 0.5, ant.y + 0.5

    def pan(self, dx_pixels, dy_pixels):
        self.x -= dx_pixels / self.cell_size
        self.y -= dy_pixels / self.cell_size

    def zoom(self, wheel_y):
        self.cell_size = max(
            MIN_CELL_SIZE,
            min(MAX_CELL_SIZE, self.cell_size + wheel_y * max(1, self.cell_size // 8)),
        )

    def screen_origin(self, screen_size):
        width, height = screen_size
        ox = round(width / 2 - self.x * self.cell_size)
        oy = round(height / 2 - self.y * self.cell_size)
        return ox, oy
