import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH = 800
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AUTODRIVE AI - Self Driving Car")

# Colors
GREEN = (34, 139, 34)
GRAY = (60, 60, 60)
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Clock and fonts
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 65)

# Car properties
car_width = 40
car_height = 70

car_x = 380
car_y = 530

car_speed = 5

# Obstacle properties
obstacle_width = 50
obstacle_height = 70
obstacle_speed = 5

obstacle_x = random.choice([250, 350, 450, 500])
obstacle_y = -100

# Score
score = 0

# Game status
game_over = False


def reset_game():
    global car_x, car_y, obstacle_x, obstacle_y
    global score, game_over

    car_x = 380
    car_y = 530

    obstacle_x = random.choice([250, 350, 450, 500])
    obstacle_y = -100

    score = 0
    game_over = False


# Main game loop
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r and game_over:
                reset_game()

            if event.key == pygame.K_ESCAPE:
                running = False

    if not game_over:

        # Keyboard controls
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            car_x -= car_speed

        if keys[pygame.K_RIGHT]:
            car_x += car_speed

        if keys[pygame.K_UP]:
            car_y -= car_speed

        if keys[pygame.K_DOWN]:
            car_y += car_speed

        # Prevent car from leaving the road
        car_x = max(205, min(car_x, 555))
        car_y = max(0, min(car_y, HEIGHT - car_height))

        # Move obstacle
        obstacle_y += obstacle_speed

        # When obstacle leaves the screen
        if obstacle_y > HEIGHT:

            obstacle_y = -100
            obstacle_x = random.choice([250, 350, 450, 500])

            score += 1

        # Create collision rectangles
        car_rect = pygame.Rect(
            car_x, car_y, car_width, car_height
        )

        obstacle_rect = pygame.Rect(
            obstacle_x, obstacle_y,
            obstacle_width, obstacle_height
        )

        # Collision detection
        if car_rect.colliderect(obstacle_rect):
            game_over = True

    # Draw background
    screen.fill(GREEN)

    # Draw road
    pygame.draw.rect(
        screen, GRAY, (200, 0, 400, HEIGHT)
    )

    # Road boundaries
    pygame.draw.line(
        screen, WHITE, (200, 0), (200, HEIGHT), 5
    )

    pygame.draw.line(
        screen, WHITE, (600, 0), (600, HEIGHT), 5
    )

    # Lane divider
    for y in range(0, HEIGHT, 100):
        pygame.draw.line(
            screen, WHITE,
            (400, y), (400, y + 50), 4
        )

    # Draw car
    pygame.draw.rect(
        screen, BLUE,
        (car_x, car_y, car_width, car_height)
    )

    # Draw obstacle
    pygame.draw.rect(
        screen, RED,
        (obstacle_x, obstacle_y,
         obstacle_width, obstacle_height)
    )

    # Display score
    score_text = font.render(
        f"Score: {score}", True, WHITE
    )

    screen.blit(score_text, (20, 20))

    # Game over screen
    if game_over:

        game_text = big_font.render(
            "COLLISION!", True, RED
        )

        restart_text = font.render(
            "Press R to Restart", True, WHITE
        )

        screen.blit(
            game_text,
            (WIDTH // 2 - 130, HEIGHT // 2 - 50)
        )

        screen.blit(
            restart_text,
            (WIDTH // 2 - 120, HEIGHT // 2 + 20)
        )

    pygame.display.update()

    clock.tick(60)

pygame.quit()
sys.exit()