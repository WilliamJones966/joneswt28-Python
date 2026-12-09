import pygame
import math
import random

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


class Paddle(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface([20, 120])
        self.image.fill(WHITE)
        self.image.set_colorkey(WHITE)

        # draw it
        pygame.draw.rect(self.image, WHITE, [0, 0, 20, 120])
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def update(self):
        super().update()
        self.rect.x += self.direction
        if self.rect.x > 720:
            self.rect.x = -20
        if self.rect.x < -20:
            self.rect.x = 720


class Ball(pygame.sprite.Sprite):
    def __init__(self):
        pass


pygame.init()
screensize = [900, 600]
screen = pygame.display.set_mode(screensize)

pygame.display.set_caption("Pong")

clock = pygame.time.Clock()

all_sprites_grp = pygame.sprite.Group()
balls_grp = pygame.sprite.Group()
paddle1 = Paddle(50, 200)
for _ in range(3):
    pass


gameover = False

while not gameover:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameover = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                paddle1.speed -= 3
            if event.key == pygame.DOWN:
                paddle1.speed += 3


        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                pass

    screen.fill(BLACK)






    all_sprites_grp.update()
    ball_hit_list = pygame.sprite.spritecollide(paddle1, balls_grp, False)
    for ball in ball_hit_list:
        pass

pygame.quit()