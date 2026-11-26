import pygame

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

pygame.init()

size = (700, 500)
screen = pygame.display.set_mode(size)

pygame.display.set_caption("rising sun")

running = True

clock = pygame.time.Clock()

sunx = 0
suny = 700
sunxvel = 0
sunyvel = 0


while running:
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


    pygame.draw.circle(screen, (255, 220, 0), (sunx, suny), 30)
    

    pygame.draw.rect(screen, (60, 150, 70), (0, 450, 700, 150))


    pygame.draw.rect(screen, (100, 170, 110), (400, 325, 200, 125))
    pygame.draw.polygon(screen, (150, 55, 45), [(380, 325), (500, 245), (620, 325)])
    pygame.draw.rect(screen, (100, 65, 40), (420, 370, 45, 80))
    pygame.draw.rect(screen, (120, 200, 230), (475, 345, 40, 40))
    pygame.draw.rect(screen, (120, 200, 230), (530, 345, 40, 40))




    clock.tick(60)

    pygame.display.flip()
    