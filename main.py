import pygame

pygame.init()

width = 800
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Smart Chase - Step 13")

clock = pygame.time.Clock()

player_rect = pygame.Rect(100, 100, 40, 40)
coin_rect = pygame.Rect(300, 200, 20, 20)
player_speed = 5

background_color = (30, 30, 30)

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_rect.x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_rect.x += player_speed
    if keys[pygame.K_UP]:
        player_rect.y -= player_speed
    if keys[pygame.K_DOWN]:
        player_rect.y += player_speed

    if player_rect.colliderect(coin_rect):
        background_color = (0, 80, 0)
    else:
        background_color = (30, 30, 30)

    screen.fill(background_color)
    pygame.draw.rect(screen, (50, 150, 255), player_rect)
    pygame.draw.rect(screen, (80, 255, 120), coin_rect)
    pygame.display.flip()

pygame.quit()