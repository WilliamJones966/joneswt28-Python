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
import time

class Drop:
    def __init__(self, colour, size, velocity):
        self.x = 0
        self.y = 0
        self.colour = colour
        self.size = size
        self.velocity = velocity


    def move(self):
        if self.y > 500:
            self.x = random.randint(-2,702)
            self.y = 0
        self.y = self.y + self.velocity

    def draw(self):
        pygame.draw.rect(screen, self.colour, [self.x, self.y, 3, 2])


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
drops = [Drop(random.choice([LIGHTBLUE,WHITE,RED]), random.randint(1,6), random.randint(5,10)) for _ in range(1000)]
for drop in drops:
    drop.x = random.randint(-2,702)
    drop.y = random.randint(-2,502)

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
    for drop in drops:
        drop.move()
       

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
    pygame.draw.rect(screen, (100, 170, 110), (400, 325, 200, 125))
    pygame.draw.polygon(screen, (150, 55, 45), [(380, 325), (500, 245), (620, 325)])
    pygame.draw.rect(screen, (100, 65, 40), (420, 370, 45, 80))
    pygame.draw.rect(screen, (120, 200, 230), (475, 345, 40, 40))
    pygame.draw.rect(screen, (120, 200, 230), (530, 345, 40, 40))

    # Sun
    pygame.draw.ellipse(screen, YELLOW, [x, y, 60, 60], 0)

    for i in drops:
        i.draw()


    if random.randint(1,100) == 1:
        screen.fill(RED)
        pygame.display.flip()
        time.sleep(1)



    # --- Go ahead and update the screen with what we've drawn.
    pygame.display.flip()

    # --- Limit to 60 frames per second
    clock.tick(60)

# Close the window and quit.
pygame.quit()