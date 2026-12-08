# Cellular Automata Simulator

A Python-based implementation of Conway's Game of Life using NumPy and Pygame. The project simulates cellular automata on a two-dimensional grid and provides a graphical interface to visualize cell evolution across generations.

## Features

- Two-dimensional grid-based simulation.
- Implementation of Conway's Game of Life rules.
- NumPy-based grid operations.
- Support for dead and toroidal boundary conditions.
- Real-time graphical visualization using Pygame.
- Random grid initialization.
- Pause and resume simulation.
- Manual generation stepping.
- Reset and randomize controls.
- Automated tests using pytest.

## Technologies Used

- Python
- NumPy
- Pygame
- Pytest

## Project Structure

```text
cellular-automata-simulator/
│
├── engine/
│   ├── __init__.py
│   ├── grid.py
│   ├── rules.py
│   ├── boundaries.py
│   └── simulation.py
│
├── visualization/
│   ├── __init__.py
│   ├── renderer.py
│   ├── colors.py
│   └── camera.py
│
├── tests/
│   ├── test_grid.py
│   ├── test_rules.py
│   ├── test_pattern.py
│   └── test_simulation.py
│
├── main.py
├── config.py
├── requirements.txt
└── README.md
```

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/YASHcode-IIITV/NomNom-s-game-of-life-.git
```

**2. Navigate to the project directory**

```bash
cd NomNom-s-game-of-life-
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

## Running the Project

Start the simulator using:

```bash
python main.py
```

## Controls
