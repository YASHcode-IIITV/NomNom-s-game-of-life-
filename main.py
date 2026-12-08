import pygame

from engine.simulation import Simulation
from visualization.renderer import Renderer

pygame.init()

WIDTH = 1000
HEIGHT = 700

ROWS = 60
COLS = 80

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cellular Automata Simulator")

clock = pygame.time.Clock()

simulation = Simulation(ROWS, COLS)
simulation.randomize(0.25)

renderer = Renderer(screen, ROWS, COLS)

STEP_INTERVAL = 150
accumulator = 0

running = True
paused = False

while running:

    elapsed_time = clock.tick(60)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            elif event.key == pygame.K_SPACE:
                paused = not paused
                accumulator = 0

            elif event.key == pygame.K_n and paused:
                simulation.step()

            elif event.key == pygame.K_r:
                simulation.reset()
                accumulator = 0

            elif event.key == pygame.K_g:
                simulation.randomize(0.25)
                accumulator = 0

    # Update simulation only when running
    if not paused:
        accumulator += elapsed_time
        while accumulator >= STEP_INTERVAL:
            simulation.step()
            accumulator -= STEP_INTERVAL

    # Render
    renderer.draw_grid(simulation.grid.cells)
    pygame.display.flip()
pygame.quit()
