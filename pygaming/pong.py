import pygame

WHITE = (255, 255, 255)

class Block(pygame.sprite.Sprite):
    def __init__(self, colour, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(colour)
        self.image.fill(WHITE)
        self.image.set_colorkey(WHITE)
        pygame.draw.ellipse(self.image, colour, [0, 0, width, height])

pygame.init()

gameover = False



while not gameover:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameover = True

