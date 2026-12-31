# Boids Flocking Simulation

An interactive Python simulation of Craig Reynolds' **Boids** algorithm built with `pygame-ce`. Demonstrates emergent flocking behavior using three local steering rules—**Alignment**, **Cohesion**, and **Separation**—with real-time predator evasion controlled by the mouse cursor.

![Boids Simulation Demo](Boids-Simulation.gif)

## Features
- **Emergent Flocking:** 80 autonomous agents following local vector-based steering rules with no central controller.
- **Interactive Predator:** Move the mouse cursor through the flock to trigger real-time flee/evasion behavior.
- **Animated Vector Graphics:** High-contrast 4-point flapping bird silhouettes rendered using sinusoidal wing oscillation and `pygame.Vector2` rotations.
- **Smooth 60 FPS Loop:** Fixed-timestep loop with frame-rate limiting, screen wrapping, and defensive normalization checks.

## Tech Stack
- **Language:** Python
- **Library:** `pygame-ce`

## How to Run Locally
```bash
git clone [https://github.com/](https://github.com/)<your-username>/boids-simulation.git
cd boids-simulation
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Press **`Esc`** or close the window to exit.

## Architecture
- `main.py` — Initializes the window, manages the 60 FPS game loop, captures mouse/keyboard events, and coordinates frame rendering.
- `boid.py` — Encapsulates the `Boid` class, handling position/velocity/acceleration state, the three flocking rules, predator evasion (`flee`), and vector-based drawing.
