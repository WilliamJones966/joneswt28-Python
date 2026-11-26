"""
Pygame base template for opening a window

Sample Python/Pygame Programs
Simpson College Computer Science
http://programarcadegames.com/
http://simpson.edu/computer-science/

Explanation video: http://youtu.be/vRB_983kUMc
"""

import pygame
import math
import random

class Drop:
    def __init__(self):
        self.x = random.randint(1,699)
        self.y = random.randint(1,499)


# Define some colors
BLACK = (0, 0, 0)
WHITE = (0xFF, 0b11111111, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (6, 19, 128)
YELLOW = (255,255,0)
LIGHTBLUE = (30, 160, 230)

pygame.init()

# Set the width and height of the screen [width, height]
size = (700, 500)
screen = pygame.display.set_mode(size)

pygame.display.set_caption("My Game")

# Loop until the user clicks the close button.
game_over = False

# Used to manage how fast the screen updates
clock = pygame.time.Clock()

frame = 800
frames = 1200
cx, cy = 320, 500   # Centre
a, b = 600, 490     # Semi-major and semi-minor axes
drops = [Drop() for _ in range(1000)]

# -------- Main Program Loop -----------
while not game_over:
    # --- Main event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

    # --- Game logic should go here
    theta = 2 * math.pi * frame / frames
    x = round(cx + a * math.cos(theta))
    y = round(cy + b * math.sin(theta))
    frame = (frame + 1) % frames
    for i in drops:
        if i.x > 500:
            i.y = 0
            i.x = random.randint(1,699)
        i.y = i.y + 3
    

    # --- Screen-clearing code goes here

    # Here, we clear the screen to white. Don't put other drawing commands
    # above this, or they will be erased with this command.

    # If you want a background image, replace this clear with blit'ing the
    # background image.
    screen.fill(WHITE)

    # --- Drawing code should go here
    # Garden
    pygame.draw.rect(screen, GREEN, [0, 300, 700, 200], 0)

    # Sky
    if y < 300:
        pygame.draw.rect(screen, BLUE, [0, 0, 700, 300], 0)
    else:
        pygame.draw.rect(screen, BLACK, [0, 0, 700, 300], 0)

    # House
    pygame.draw.rect(screen, RED, [300, 200, 100, 100], 0)

    # Sun
    pygame.draw.ellipse(screen, YELLOW, [x, y, 60, 60], 0)

    for i  in drops:
        pygame.draw.rect(screen, LIGHTBLUE, [i[0], i[1], 3, 2])

    # --- Go ahead and update the screen with what we've drawn.
    pygame.display.flip()

    # --- Limit to 60 frames per second
    clock.tick(60)

# Close the window and quit.
pygame.quit()