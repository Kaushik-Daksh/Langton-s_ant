"""Langton's ant in pygame.

Space        pause / resume
Right / Left step forward / back (when paused, hold to repeat)
Up / Down    faster / slower
W            toggle wrap-around walls (restarts)
G            grid lines on/off
F            follow the ant on/off
Drag         scroll the grid       Mouse wheel  zoom
R            reset
"""
import math
import pygame

WINDOW = (960, 720)
WRAP_SIZE = (120, 90)  # cells, used only in wrap mode
# up, right, down, left (screen y grows downward)
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]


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
        self.black ^= {cell}  # flip the colour
        self._move(1)
        self.steps += 1

    def backward(self):
        if self.steps == 0:
            return
        self._move(-1)
        cell = (self.x, self.y)
        self.black ^= {cell}  # restore the old colour
        # undo the turn that colour caused
        self.d = (self.d + (1 if cell in self.black else -1)) % 4
        self.steps -= 1


def main():
    pygame.init()
    screen = pygame.display.set_mode(WINDOW, pygame.RESIZABLE)
    pygame.display.set_caption("Langton's Ant")
    font = pygame.font.SysFont("consolas", 16)
    clock = pygame.time.Clock()
    pygame.key.set_repeat(300, 40)

    ant = Ant()
    cam_x, cam_y = 0.5, 0.5  # cell coordinate at the centre of the window
    size = 12                # pixels per cell
    speed, running, grid, follow = 4, True, True, False

    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                return
            if e.type == pygame.KEYDOWN:
                reset = False
                if e.key == pygame.K_SPACE:
                    running = not running
                elif e.key == pygame.K_RIGHT and not running:
                    ant.forward()
                elif e.key == pygame.K_LEFT and not running:
                    ant.backward()
                elif e.key == pygame.K_UP:
                    speed = min(speed * 2, 1024)
                elif e.key == pygame.K_DOWN:
                    speed = max(speed // 2, 1)
                elif e.key == pygame.K_g:
                    grid = not grid
                elif e.key == pygame.K_f:
                    follow = not follow
                elif e.key == pygame.K_w:
                    ant, reset = Ant(not ant.wrap), True
                elif e.key == pygame.K_r:
                    ant, reset = Ant(ant.wrap), True
                if reset:
                    cam_x, cam_y = ant.x + 0.5, ant.y + 0.5
            elif e.type == pygame.MOUSEMOTION and e.buttons[0]:
                cam_x -= e.rel[0] / size
                cam_y -= e.rel[1] / size
                follow = False
            elif e.type == pygame.MOUSEWHEEL:
                size = max(2, min(48, size + e.y * max(1, size // 8)))

        if running:
            for _ in range(speed):
                ant.forward()
        if follow:
            cam_x, cam_y = ant.x + 0.5, ant.y + 0.5

        w, h = screen.get_size()
        # screen position of cell (0, 0)
        ox = round(w / 2 - cam_x * size)
        oy = round(h / 2 - cam_y * size)

        def rect(x, y):
            return pygame.Rect(ox + x * size, oy + y * size, size, size)

        if ant.wrap:
            screen.fill((150, 150, 150))  # outside the walls
            area = pygame.Rect(ox, oy, WRAP_SIZE[0] * size, WRAP_SIZE[1] * size)
            screen.fill("white", area)
        else:
            area = screen.get_rect()
            screen.fill("white")

        for x, y in ant.black:
            r = rect(x, y)
            if r.colliderect(screen.get_rect()):
                screen.fill((20, 20, 20), r)
        screen.fill("red", rect(ant.x, ant.y))

        if grid and size >= 4:
            visible = area.clip(screen.get_rect())
            first_x = ox + math.ceil((visible.left - ox) / size) * size
            first_y = oy + math.ceil((visible.top - oy) / size) * size
            for px in range(first_x, visible.right + 1, size):
                pygame.draw.line(screen, (200, 200, 200), (px, visible.top), (px, visible.bottom))
            for py in range(first_y, visible.bottom + 1, size):
                pygame.draw.line(screen, (200, 200, 200), (visible.left, py), (visible.right, py))

        status = (f"step {ant.steps}  speed {speed}  "
                  f"{'wrap' if ant.wrap else 'infinite'}  "
                  f"{'running' if running else 'paused'}"
                  f"{'  following' if follow else ''}")
        screen.blit(font.render(status, True, "black", (255, 240, 170)), (8, 8))
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()