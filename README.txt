Langton's Ant - modular Pygame version

Requirements:
    Python 3.9+
    pygame (install with: pip install -r requirements.txt)

Run from this directory:
    python -m langtons_ant.main

Controls:
    Space        Pause / resume
    Right/Left   Step forward / backward (when paused; hold to repeat)
    Up/Down      Faster / slower
    W            Toggle wrap-around walls (restarts)
    G            Toggle grid lines
    F            Follow the ant
    Drag         Pan the view
    Mouse wheel  Zoom
    R            Reset

The refactor preserves the original simulation rules and snap-follow camera behavior.
