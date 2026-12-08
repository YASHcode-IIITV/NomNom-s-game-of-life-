
import pygame


class Renderer:
    def __init__(self, screen, rows, cols):
        self.screen = screen
        self.rows = rows
        self.cols = cols

        self.cell_size = 10

        self.alive_color = (80, 220, 130)
        self.dead_color = (25, 28, 38)
        self.grid_color = (45, 50, 65)

    def draw_grid(self, cells):

        self.screen.fill(self.dead_color)

        for row in range(self.rows):
            for col in range(self.cols):

                x = col * self.cell_size
                y = row * self.cell_size

                if cells[row, col] == 1:
                    color = self.alive_color
                else:
                    color = self.dead_color

                rect = pygame.Rect(
                    x, y,
                    self.cell_size,
                    self.cell_size
                )

                pygame.draw.rect(self.screen, color, rect)

                pygame.draw.rect(
                    self.screen,
                    self.grid_color,
                    rect,
                    1
                )
