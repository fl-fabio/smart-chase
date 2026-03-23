import pygame
import random

pygame.init()

width = 800
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Smart Chase - Step 18")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

player_rect = pygame.Rect(100, 100, 40, 40)
enemy_rect = pygame.Rect(500, 300, 40, 40)
coin_rect = pygame.Rect(300, 200, 20, 20)

player_speed = 5
enemy_speed = 2
score = 0
game_over = False

def draw_text_centered(surface, text, font, color, y):
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(width // 2, y))
    surface.blit(text_surface, text_rect)

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]: player_rect.x -= player_speed
        if keys[pygame.K_RIGHT]: player_rect.x += player_speed
        if keys[pygame.K_UP]: player_rect.y -= player_speed
        if keys[pygame.K_DOWN]: player_rect.y += player_speed

        if player_rect.x < 0: player_rect.x = 0
        if player_rect.x > width - player_rect.width:
            player_rect.x= width - player_rect.width
        if player_rect.y < 0: player_rect.y = 0
        if player_rect.y > height - player_rect.width:
            player_rect.y  = height - player_rect.height

        if enemy_rect.x < player_rect.x:
            enemy_rect.x += enemy_speed
        elif enemy_rect.x > player_rect.x:
            enemy_rect.x -= enemy_speed

        if enemy_rect.y < player_rect.y:
            enemy_rect.y += enemy_speed
        elif enemy_rect.y > player_rect.y:
            enemy_rect.y -= enemy_speed

        if player_rect.colliderect(coin_rect):
            score += 1
            coin_rect.x = random.randint(0, width - coin_rect.width)
            coin_rect.y = random.randint(0, height - coin_rect.height)

        if player_rect.colliderect(enemy_rect):
            game_over = True

        score_text = font.render(f"Score: {score}", True, (255, 255, 255))

        screen.fill((30, 30, 30))
        pygame.draw.rect(screen, (50, 150, 255), player_rect)
        pygame.draw.rect(screen, (255, 80, 80), enemy_rect)
        pygame.draw.rect(screen, (80, 255, 120), coin_rect)
        screen.blit(score_text, (20, 20))
    else:
        screen.fill((20, 20, 20))

        draw_text_centered(
            screen,
            "GAME OVER",
            big_font,
            (255, 80, 80),
            height // 2 - 50
        )

        draw_text_centered(
            screen,
            f"Final score: {score}",
            font,
            (255, 255, 255),
            height // 2 + 20
        )

    pygame.display.flip()

pygame.quit()