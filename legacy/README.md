# Langton's Ant

A Python implementation of **Langton's Ant**, a cellular automaton that demonstrates how simple rules can produce surprisingly complex patterns.

Built using Python and Tkinter, this project provides a real-time graphical simulation with controls for pausing, stepping through iterations, adjusting simulation speed, and resetting the ant.

## About Langton's Ant

Langton's Ant is a two-dimensional cellular automaton consisting of an ant moving across a grid of black and white cells.

The ant follows two simple rules:

- **White cell:** Turn 90° right, flip the cell to black, and move forward.
- **Black cell:** Turn 90° left, flip the cell to white, and move forward.

Despite these simple rules, the ant produces remarkably complex behaviour. After an initial period of seemingly chaotic movement, it eventually develops a repeating structure known as the **highway**.

## Features

- Real-time graphical simulation using Tkinter.
- Automatic simulation with adjustable speed.
- Pause and resume functionality.
- Single-step execution for examining individual iterations.
- Reset functionality.
- Efficient rendering that updates only the cell visited by the ant.
- Toroidal grid with edge wrapping.

## Getting Started

### Requirements

- Python 3.8 or later
- Tkinter (included with most standard Python installations)

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Kaushik-Daksh/Langton-s_ant.git
   ```

2. Navigate into the project directory:

   ```bash
   cd Langton-s_ant
   ```

3. Navigate into the legacy directory and run the simulation:

   ```bash
   cd legacy
   python "Langton's ant.py"
   ```

## Controls

| Key | Action |
|---|---|
| `Space` | Pause / Resume |
| `Right Arrow` | Execute one step while paused |
| `Up Arrow` | Increase simulation speed |
| `Down Arrow` | Decrease simulation speed |
| `R` | Reset simulation |

## Implementation Details

- **Grid dimensions:** 120 × 90 cells.
- **Cell size:** 6 × 6 pixels.
- **Initial ant position:** Centre of the grid.
- **Initial direction:** Up.
- **Initial cell state:** All cells are white.
- **Initial simulation speed:** 8 steps per frame.
- **Maximum simulation speed:** 512 steps per frame.

### Technical Approach

- A Python `set` stores the coordinates of black cells, avoiding the need to store every white cell.
- A dictionary maps black-cell coordinates to their corresponding Tkinter canvas rectangle IDs.
- The simulation updates only the cell visited during each iteration instead of redrawing the entire grid.
- Direction changes are handled using modular arithmetic.
- Grid boundaries use wraparound, allowing the ant to reappear on the opposite edge.

## Built With

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html)

## License

This project is licensed under the MIT License. See the [LICENSE](../LICENSE) file for details.