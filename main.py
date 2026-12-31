import pygame   # Loads the library that handles the window, keyboard/mouse input, and drawing.
import sys      # Gives us sys.exit() to cleanly shut down the Python program at the end.
from boid import Boid
import random

# --- Window Settings ---
WIDTH, HEIGHT = 1280, 520  # Sets the window size in pixels (1280 wide, 720 tall—standard HD).
FPS = 60    #Frames Per Second. We want the screen to redraw 60 times every second so movement looks smooth.

# Colors in Pygame use RGB tuples (Red, Green, Blue), each from 0 to 255. Pure black is (0, 0, 0); this slightly blueish dark shade gives it a sharper, modern look.
BG_COLOR = (11, 15, 25)  # Deep midnight slate (looks way sharper than pure black)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Boids Flocking Simulation")
    clock = pygame.time.Clock()
    flock = [Boid(random.randint(0,WIDTH),random.randint(0,HEIGHT)) for _ in range(80)]

    running = True
    while running:
        # 1. Handle Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # 2. Update
        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        for boid in flock:
            boid.apply_behaviors(flock, mouse_pos)
            boid.update(WIDTH, HEIGHT)


        # 3. Draw
        screen.fill(BG_COLOR)
        for boid in flock:
            boid.draw(screen)
            pygame.draw.circle(screen, (239, 68, 68), mouse_pos, 10, 1)

        pygame.display.flip()

        # Keep the simulation at a smooth 60 frames per second
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
