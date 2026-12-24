
"""Pygame application loop and input handling."""

import pygame

from .ant import Ant
from .camera import Camera
from .renderer import Renderer
from .settings import FPS, INITIAL_SPEED, MAX_SPEED, MIN_SPEED, WINDOW


class LangtonsAntApp:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode(WINDOW, pygame.RESIZABLE)
        pygame.display.set_caption("Langton's Ant")

        self.font = pygame.font.SysFont("consolas", 16)
        self.clock = pygame.time.Clock()

        pygame.key.set_repeat(300, 40)

        self.ant = Ant()
        self.camera = Camera()
        self.renderer = Renderer(self.font)

        self.speed = INITIAL_SPEED
        self.running = True
        self.grid = True
        self.follow = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                reset = False

                if event.key == pygame.K_SPACE:
                    self.running = not self.running

                elif event.key == pygame.K_RIGHT and not self.running:
                    self.ant.forward()

                elif event.key == pygame.K_LEFT and not self.running:
                    self.ant.backward()

                elif event.key == pygame.K_UP:
                    self.speed = min(self.speed * 2, MAX_SPEED)

                elif event.key == pygame.K_DOWN:
                    self.speed = max(self.speed // 2, MIN_SPEED)

                elif event.key == pygame.K_g:
                    self.grid = not self.grid

                elif event.key == pygame.K_f:
                    self.follow = not self.follow

                elif event.key == pygame.K_w:
                    self.ant = Ant(not self.ant.wrap)
                    reset = True

                elif event.key == pygame.K_r:
                    self.ant = Ant(self.ant.wrap)
                    reset = True

                if reset:
                    self.camera.center_on_ant(self.ant)

            elif event.type == pygame.MOUSEMOTION and event.buttons[0]:
                self.camera.pan(*event.rel)
                self.follow = False

            elif event.type == pygame.MOUSEWHEEL:
                self.camera.zoom(event.y)

        return True

    def run(self):
        alive = True

        while alive:
            alive = self.handle_events()

            if not alive:
                break

            # Get frame duration in seconds.
            delta_time = self.clock.tick(FPS) / 1000.0

            if self.running:
                for _ in range(self.speed):
                    self.ant.forward()

            if self.follow:
                self.camera.follow_ant(
                    self.ant,
                    delta_time,
                    self.screen.get_size(),
                )

            self.renderer.draw(
                self.screen,
                self.ant,
                self.camera,
                self.speed,
                self.running,
                self.grid,
                self.follow,
            )

            pygame.display.flip()

        pygame.quit()
