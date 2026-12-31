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

# Discrete zoom steps, from smallest to largest cell size. Fixed steps keep
# zooming reversible and avoid rounding drift.
ZOOM_LEVELS = (
    2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 24, 28, 32, 36, 40, 44, 48,
)

INITIAL_CELL_SIZE = 12
MIN_CELL_SIZE = ZOOM_LEVELS[0]
MAX_CELL_SIZE = ZOOM_LEVELS[-1]

INITIAL_SPEED = 4
MAX_SPEED = 1024
MIN_SPEED = 1

# Camera smoothing time constants, in seconds.
# Larger values produce smoother movement but increase camera lag.
TARGET_SMOOTHING = 0.5
CAMERA_SMOOTHING = 0.3

# Predictive lead applied to the gap between the two smoothed positions.
# Set to 0 to disable prediction entirely.
FOLLOW_LEAD = 1.6

FPS = 60
