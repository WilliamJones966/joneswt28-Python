"""
Pygame base template for opening a window

Sample Python/Pygame Programs
Simpson College Computer Science
http://programarcadegames.com/
http://simpson.edu/computer-science/

Explanation video: http://youtu.be/vRB_983kUMc
"""

import pygame
import random

# Define some colors
BLACK = (0, 0, 0)
WHITE = (0xFF, 0b11111111, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

class Block(pygame.sprite.Sprite):
    def __init__(self, height, width, colour):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(WHITE)
        self.image.set_colorkey(WHITE)
        self.colour = colour
        self.colours = [BLACK, WHITE, RED, GREEN]
        self.width = width
        self.height = height
        # Draw the ellipse
        pygame.draw.ellipse(self.image, self.colour, [0, 0, self.width, self.height])
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(1,680)
        self.rect.y = random.randint(1,480)
        self.frame = 0

    def update(self):
        self.frame += 1
        if self.frame % 60 == 0:
            self.colour = random.choice(self.colours)
            pygame.draw.rect(self.image, self.colour, [0, 0, self.width, self.height])



pygame.init()

# Set the width and height of the screen [width, height]
size = (700, 500)
screen = pygame.display.set_mode(size)

pygame.display.set_caption("My Game")

# Loop until the user clicks the close button.
game_over = False

# Used to manage how fast the screen updates
clock = pygame.time.Clock()

x_pos = 0
direction = 1

all_sprites_grp = pygame.sprite.Group()
for _ in range(70):
    my_block = Block(20,20,RED)
    all_sprites_grp.add(my_block)

# -------- Main Program Loop -----------
while not game_over:
    # --- Main event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

    # --- Game logic should go here
    if x_pos > size[0] or x_pos < 0:
        direction = direction * -1 
    x_pos = x_pos + direction

    all_sprites_grp.update()
    # --- Screen-clearing code goes here

    # Here, we clear the screen to white. Don't put other drawing commands
    # above this, or they will be erased with this command.

    # If you want a background image, replace this clear with blit'ing the
    # background image.
    screen.fill(WHITE)

    # --- Drawing code should go here

    pygame.draw.rect(screen, RED, [x_pos, 50, 20, 25], 0)
    all_sprites_grp.draw(screen)

    # --- Go ahead and update the screen with what we've drawn.
    pygame.display.flip()

    # --- Limit to 60 frames per second
    clock.tick(60)

# Close the window and quit.
pygame.quit()