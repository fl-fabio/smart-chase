import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Smart Chase - Step 6")

clock = pygame.time.Clock()

color = 0
direction = 1

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    color += direction

    if color >= 255:
        direction = -1
    if color <= 0:
        direction = 1

    screen.fill((color, 30, 30))
    pygame.display.flip()

pygame.quit()