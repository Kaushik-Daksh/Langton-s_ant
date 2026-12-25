"""Langton's ant with tkinter.
Keys: Space pause, Right arrow single step (when paused), Up/Down speed, R reset.
"""
import tkinter as tk

WIDTH, HEIGHT, CELL = 120, 90, 6
# up, right, down, left (screen y grows downward)
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]


def step(black, x, y, d):
    """Apply one move. `black` is the set of black cells."""
    if (x, y) in black:
        d = (d - 1) % 4          # black: turn left
        black.remove((x, y))     # flip to white
    else:
        d = (d + 1) % 4          # white: turn right
        black.add((x, y))        # flip to black
    dx, dy = DIRECTIONS[d]
    # wrap around the edges
    return (x + dx) % WIDTH, (y + dy) % HEIGHT, d


class App:
    def __init__(self, root):
        self.root = root
        root.title("Langton's Ant")
        self.label = tk.Label(root, font=("Courier", 12))
        self.label.pack()
        self.canvas = tk.Canvas(root, width=WIDTH * CELL,
                                height=HEIGHT * CELL, bg="white")
        self.canvas.pack()
        root.bind("<space>", lambda e: self.toggle())
        root.bind("<Right>", lambda e: self.single_step())
        root.bind("<Up>", lambda e: self.change_speed(2))
        root.bind("<Down>", lambda e: self.change_speed(0.5))
        root.bind("r", lambda e: self.reset())
        self.speed = 8  # steps per frame
        self.reset()
        self.loop()

    def reset(self):
        self.canvas.delete("all")
        self.black = set()
        self.cells = {}  # (x, y) -> canvas rectangle id
        self.x, self.y, self.d = WIDTH // 2, HEIGHT // 2, 0
        self.steps = 0
        self.running = True
        self.ant = self.canvas.create_rectangle(0, 0, 0, 0, fill="red", width=0)
        self.draw_ant()

    def box(self, x, y):
        return x * CELL, y * CELL, (x + 1) * CELL, (y + 1) * CELL

    def advance(self):
        pos = (self.x, self.y)
        self.x, self.y, self.d = step(self.black, self.x, self.y, self.d)
        self.steps += 1
        # redraw only the one cell that changed
        if pos in self.black:
            self.cells[pos] = self.canvas.create_rectangle(
                *self.box(*pos), fill="black", width=0)
        else:
            self.canvas.delete(self.cells.pop(pos))

    def draw_ant(self):
        self.canvas.coords(self.ant, *self.box(self.x, self.y))
        self.canvas.tag_raise(self.ant)
        self.label.config(text=f"Step {self.steps}   speed {self.speed}")

    def toggle(self):
        self.running = not self.running

    def single_step(self):
        if not self.running:
            self.advance()
            self.draw_ant()

    def change_speed(self, factor):
        self.speed = max(1, min(512, int(self.speed * factor)))
        self.draw_ant()

    def loop(self):
        if self.running:
            for _ in range(self.speed):
                self.advance()
            self.draw_ant()
        self.root.after(16, self.loop)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()