import numpy as np
from engine.grid import Grid
from engine.rules import conway_rule
from engine.boundaries import count_neighbors


class Simulation:
    def __init__(self, rows=60, cols=80, boundary="dead"):
        self.grid = Grid(rows, cols)
        self.rows = rows
        self.cols = cols
        self.boundary = boundary
        self.generation = 0

        self.next_grid = np.zeros(
            (rows, cols), dtype=np.uint8
        )

    def step(self):
        current = self.grid.cells

        for row in range(self.rows):
            for col in range(self.cols):
                alive = current[row, col]

                neighbors = count_neighbors(
                    current, row, col, self.boundary
                )

                self.next_grid[row, col] = conway_rule(
                    alive, neighbors
                )

        self.grid.cells, self.next_grid = (
            self.next_grid, self.grid.cells
        )

        self.generation += 1

    def randomize(self, probability=0.3):
        if not 0 <= probability <= 1:
            raise ValueError("Probability must be between 0 and 1")

        self.grid.cells[:] = (
            np.random.random((self.rows, self.cols)) < probability
        ).astype(np.uint8)

        self.next_grid.fill(0)
        self.generation = 0

    def reset(self):
        self.grid.clear()
        self.next_grid.fill(0)
        self.generation = 0

    def get_population(self):
        return self.grid.get_population()
