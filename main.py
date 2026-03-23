import pygame
import random

def move_player(player_rect, player_speed, width, height):
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_rect.x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_rect.x += player_speed
    if keys[pygame.K_UP]:
        player_rect.y -= player_speed
    if keys[pygame.K_DOWN]:
        player_rect.y += player_speed

    if player_rect.x < 0:
        player_rect.x = 0
    if player_rect.x > width - player_rect.width:
        player_rect.x = width - player_rect.width
    if player_rect.y < 0:
        player_rect.y = 0
    if player_rect.y > height - player_rect.height:
        player_rect.y = height - player_rect.height

def move_enemy(enemy_rect, player_rect, enemy_speed):
    if enemy_rect.x < player_rect.x:
        enemy_rect.x += enemy_speed
    elif enemy_rect.x > player_rect.x:
        enemy_rect.x -= enemy_speed

    if enemy_rect.y < player_rect.y:
        enemy_rect.y += enemy_speed
    elif enemy_rect.y > player_rect.y:
        enemy_rect.y -= enemy_speed

def respawn_coin(coin_rect, width, height):
    coin_rect.x = random.randint(0, width - coin_rect.width)
    coin_rect.y = random.randint(0, height - coin_rect.height)

def draw_text_centered(surface, text, font, color, y, width):
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(width // 2, y))
    surface.blit(text_surface, text_rect)

def draw_game(screen, font, player_rect, enemy_rect, coin_rect, score):
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (50, 150, 255), player_rect)
    pygame.draw.rect(screen, (255, 80, 80), enemy_rect)
    pygame.draw.rect(screen, (80, 255, 120), coin_rect)
    screen.blit(score_text, (20, 20))
    pygame.display.flip()

def main():
    pygame.init()

    width = 800
    height = 600

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Smart Chase")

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

    running = True

    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not game_over:
            move_player(player_rect, player_speed, width, height)
            move_enemy(enemy_rect, player_rect, enemy_speed)

            if player_rect.colliderect(coin_rect):
                score += 1
                respawn_coin(coin_rect, width, height)

            if player_rect.colliderect(enemy_rect):
                game_over = True

            draw_game(screen, font, player_rect, enemy_rect, coin_rect, score)
        else:
            screen.fill((20, 20, 20))

            draw_text_centered(
                screen,
                "GAME OVER",
                big_font,
                (255, 80, 80),
                height // 2 - 50,
                width
            )

            draw_text_centered(
                screen,
                f"Final score: {score}",
                font,
                (255, 255, 255),
                height // 2 + 20,
                width
            )

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()