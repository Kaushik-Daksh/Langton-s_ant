# Langton's Ant — Pygame

A modular Python implementation of Langton's Ant using Pygame.

## Demo

![Langton's Ant forming its highway pattern after 12,000 steps](assets/langtons-ant-demo.gif)

## Requirements

- Python 3.9+
- Pygame

## Installation

Clone the repository and navigate to its directory.

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Running the Simulation

Run the following command from the project directory:

```bash
python run.py
```

Alternatively, you can run the package directly:

```bash
python -m langtons_ant.main
```

## Controls

| Key / Input | Action |
|---|---|
| Space | Pause / resume |
| Right / Left | Step forward / backward (when paused; hold to repeat) |
| Up / Down | Increase / decrease simulation speed |
| W | Toggle wrap-around walls (restarts simulation) |
| G | Toggle grid lines |
| F | Toggle smooth camera following |
| R | Reset simulation |
| Mouse drag | Pan the view |
| Mouse wheel | Zoom in / out |

## Features

- Classic Langton's Ant simulation rules.
- Infinite grid by default.
- Optional finite grid with wrap-around boundaries.
- Forward and backward stepping.
- Adjustable simulation speed.
- Zoomable and pannable viewport.
- Smooth camera following with position smoothing and predictive movement.
- Modular code structure separating simulation, camera, rendering, application logic, and settings.

## Project Structure

```text
Langton-s_ant/
├── .gitignore
├── langtons_ant/
│   ├── __init__.py
│   ├── ant.py
│   ├── app.py
│   ├── camera.py
│   ├── main.py
│   ├── renderer.py
│   └── settings.py
├── legacy/
│   ├── Langton's ant.py
│   └── README.md
├── LICENSE
├── README.md
├── requirements.txt
└── run.py
```

## License

See [LICENSE](LICENSE) for licensing information.