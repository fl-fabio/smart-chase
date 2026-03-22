import pygame

pygame.init()

width = 800
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Smart Chase")

clock = pygame.time.Clock()

player_x = 100
player_y = 100
player_size = 40
player_speed = 5

coin_x = 300
coin_y = 200
coin_size = 20

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]: player_x -= player_speed
    if keys[pygame.K_RIGHT]: player_x += player_speed
    if keys[pygame.K_UP]: player_y -= player_speed
    if keys[pygame.K_DOWN]:player_y += player_speed

    if player_x < 0: player_x = 0
    if player_x > width - player_size:
        player_x = width - player_size
    if player_y < 0: player_y = 0
    if player_y > height - player_size:
        player_y = height - player_size

    screen.fill((30, 30, 30))
    pygame.draw.rect(
        screen,
        (50, 150, 255),
        (player_x, player_y, player_size, player_size)
    )
    pygame.draw.rect(
        screen,
        (80, 255, 120),
        (coin_x, coin_y, coin_size, coin_size)
    )

    pygame.display.flip()

pygame.quit()