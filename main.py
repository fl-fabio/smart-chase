import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Smart Chase - Step 4")

player_x = 100
player_y = 100
player_size = 40

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (50, 150, 255), (player_x, player_y, player_size, player_size))
    pygame.display.flip()

pygame.quit()