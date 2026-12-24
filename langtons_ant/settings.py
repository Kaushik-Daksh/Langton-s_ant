
"""Application settings and constants."""

WINDOW = (960, 720)
WRAP_SIZE = (120, 90)  # cells, used only in wrap mode
DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # up, right, down, left

BACKGROUND = (255, 255, 255)
OUTSIDE_WALLS = (150, 150, 150)
BLACK_CELL = (20, 20, 20)
GRID_COLOR = (200, 200, 200)
STATUS_BACKGROUND = (255, 240, 170)
ANT_COLOR = "red"

INITIAL_CELL_SIZE = 12
MIN_CELL_SIZE = 2
MAX_CELL_SIZE = 48

INITIAL_SPEED = 4
MAX_SPEED = 1024
MIN_SPEED = 1

# Camera settings
LOOKAHEAD_CELLS = 3.0
FOLLOW_RESPONSE = 7.0

FPS = 60
