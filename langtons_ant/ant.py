"""Langton's Ant simulation state and reversible movement."""

from .settings import DIRECTIONS, WRAP_SIZE


class Ant:
    def __init__(self, wrap=False):
        self.wrap = wrap
        self.black = set()
        self.x, self.y = (WRAP_SIZE[0] // 2, WRAP_SIZE[1] // 2) if wrap else (0, 0)
        self.d = 0
        self.steps = 0

    def _move(self, sign):
        dx, dy = DIRECTIONS[self.d]
        self.x += sign * dx
        self.y += sign * dy
        if self.wrap:
            self.x %= WRAP_SIZE[0]
            self.y %= WRAP_SIZE[1]

    def forward(self):
        cell = (self.x, self.y)
        self.d = (self.d + (-1 if cell in self.black else 1)) % 4
        self.black ^= {cell}
        self._move(1)
        self.steps += 1

    def backward(self):
        if self.steps == 0:
            return
        self._move(-1)
        cell = (self.x, self.y)
        self.black ^= {cell}
        self.d = (self.d + (1 if cell in self.black else -1)) % 4
        self.steps -= 1
