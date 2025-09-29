import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen size
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (200, 0, 0)
GREEN = (0, 200, 0)

# Clock
clock = pygame.time.Clock()

# Load player car
player_width, player_height = 50, 100
player = pygame.Rect(WIDTH//2 - player_width//2, HEIGHT - 120, player_width, player_height)

# Enemy cars
enemy_width, enemy_height = 50, 100
enemy_speed = 5
enemies = []

# Score
score = 0
font = pygame.font.SysFont("Arial", 24)

def draw_window():
    screen.fill(WHITE)

    # Draw player
    pygame.draw.rect(screen, GREEN, player)

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    # Draw score
    text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(text, (10, 10))

    pygame.display.update()

def main():
    global score
    run = True
    speed = 5

    while run:
        clock.tick(60)

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()

        # Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= speed
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += speed

        # Spawn enemies
        if random.randint(1, 40) == 1:
            enemy_x = random.randint(0, WIDTH - enemy_width)
            enemy = pygame.Rect(enemy_x, -enemy_height, enemy_width, enemy_height)
            enemies.append(enemy)

        # Move enemies
        for enemy in enemies[:]:
            enemy.y += enemy_speed
            if enemy.y > HEIGHT:
                enemies.remove(enemy)
                score += 1

            # Collision check
            if player.colliderect(enemy):
                text = font.render("GAME OVER!", True, RED)
                screen.blit(text, (WIDTH//2 - 60, HEIGHT//2))
                pygame.display.update()
                pygame.time.wait(2000)
                run = False

        draw_window()

if __name__ == "__main__":
    main()
