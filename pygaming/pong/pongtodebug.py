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

class Paddle(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface([20, 120])
        self.image.fill(WHITE)
        self.image.set_colorkey(BLACK)
        # Draw the ellipse
        pygame.draw.rect(self.image, WHITE, [0, 0, 20, 120])
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 0
    #end procedure

    def update(self):
        self.rect.y = self.rect.y + self.speed



class Block(pygame.sprite.Sprite): #Block inherits Sprite
    def __init__(self, height, width, colour):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(WHITE)
        self.image.set_colorkey(WHITE)
        # Draw the ellipse
        pygame.draw.ellipse(self.image, colour, [0, 0, width, height])
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(1,680)
        self.rect.y = random.randint(1,480)
        self.direction = -1

    def update(self):
        super().update()
        self.rect.x += self.direction
        if self.rect.x > 700:
            self.rect.x = -20
        elif self.rect.x < 0:
            self.rect.x = 720

class Brick(pygame.sprite.Sprite): #Block inherits Sprite
    def __init__(self, height, width, colour):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(WHITE)
        self.image.set_colorkey(WHITE)
        # Draw the ellipse
        self.height = height
        self.width = width
        self.colour = colour
        self.colours = [GREEN,RED]
        pygame.draw.rect(self.image, self.colour, [0, 0, width, height])
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(1,680)
        self.rect.y = random.randint(1,480)
        self.frame = 0

    def update(self):

        self.frame += 1
        if self.frame > 300:
            self.frame=0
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
balls_grp = pygame.sprite.Group()
for _ in range(3):
    my_block = Block(20,20,RED)
    all_sprites_grp.add(my_block)
    balls_grp.add(my_block)

for _ in range(3):
    my_block = Brick(40,40,GREEN)
    all_sprites_grp.add(my_block)

paddle1=Paddle(20,190)

all_sprites_grp.add(paddle1)


# -------- Main Program Loop -----------
while not game_over:
    # --- Main event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        # User pressed down on a key
        elif event.type == pygame.KEYDOWN:
            # Figure out if it was an arrow key. If so
            # adjust speed.
            if event.key == pygame.K_UP:
                paddle1.speed = -3
            elif event.key == pygame.K_DOWN:
                paddle1.speed = 3

        # User let up on a key
        elif event.type == pygame.KEYUP:
            # If it is an arrow key, reset vector back to zero
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                paddle1.speed = 0



    # --- Game logic should go here
    if x_pos > size[0] or x_pos < 0:
        direction = direction * -1 
    x_pos = x_pos + direction

    all_sprites_grp.update()
    ball_hit_list = pygame.sprite.spritecollide(paddle1, balls_grp, False)
    for ball in ball_hit_list:
        ball.direction = ball.direction * -1
    # --- Screen-clearing code goes here

    # Here, we clear the screen to white. Don't put other drawing commands
    # above this, or they will be erased with this command.

    # If you want a background image, replace this clear with blit'ing the
    # background image.
    screen.fill(BLACK)

    # --- Drawing code should go here

    pygame.draw.rect(screen, RED, [x_pos, 50, 20, 25], 0)
    all_sprites_grp.draw(screen)

    # --- Go ahead and update the screen with what we've drawn.
    pygame.display.flip()

    # --- Limit to 60 frames per second
    clock.tick(60)

# Close the window and quit.
pygame.quit()