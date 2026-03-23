import pygame

pygame.init()

width = 800
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Smart Chase - Step 15")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

player_rect = pygame.Rect(100, 100, 40, 40)
coin_rect = pygame.Rect(300, 200, 20, 20)
player_speed = 5

score = 0
coin_collected = False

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
        if not coin_collected:
            score += 1
            coin_collected = True
    else:
        coin_collected = False

    score_text = font.render(
        f"Score: {score}",
        True, (255, 255, 255)
    )

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (50, 150, 255), player_rect)
    pygame.draw.rect(screen, (80, 255, 120), coin_rect)
    screen.blit(score_text, (20, 20))
    pygame.display.flip()

pygame.quit()