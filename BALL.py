import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
screen_width = 1350
screen_height = 670

# Colors
black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)

# Screen setup
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Balls Simulator")

# Ball setup
ball_size = 25
ball_color = white
gravity = 1
jump_strength = -20
move_speed = 0.5
friction = 0.98

# Platform setup
platform_width = 200
platform_height = 20
platform_color = white
platform_speed = 5

# Dash setup
dash_speed = 20
dash_cooldown = 30

# Font setup
score_font = pygame.font.SysFont(None, 36)

# Game Over screen
def game_over_screen(score):
    font = pygame.font.SysFont(None, 72)
    text = font.render("Game Over", True, red)
    subtext = pygame.font.SysFont(None, 36).render("Press R to Restart or Q to Quit", True, white)
    score_text = score_font.render(f"Your Score: {score}", True, white)

    while True:
        screen.fill(black)
        screen.blit(text, ((screen_width - text.get_width()) // 2, screen_height // 2 - 80))
        screen.blit(score_text, ((screen_width - score_text.get_width()) // 2, screen_height // 2 - 20))
        screen.blit(subtext, ((screen_width - subtext.get_width()) // 2, screen_height // 2 + 40))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    return
                elif event.key == pygame.K_r:
                    main()
                    return

# Spawn new platforms
def spawn_platform(platforms):
    x_pos = random.randint(0, screen_width - platform_width)
    y_pos = 4
    platforms.append([x_pos, y_pos])

# Main game loop
def main():
    ball_speed = [random.choice([-5, 5]), 0]
    ball_acceleration = [0, 0]
    jumps_left = 2
    dash_timer = 0
    spawn_timer = 0
    score = 0
    score_timer = 0
    platforms = [[(screen_width - platform_width) // 2, screen_height - 500]]
    ball_pos = [platforms[0][0] + platform_width // 2, platforms[0][1] - ball_size]

    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and jumps_left > 0:
                    ball_speed[1] = jump_strength
                    jumps_left -= 1
                elif event.key == pygame.K_SPACE and dash_timer == 0:
                    keys = pygame.key.get_pressed()
                    if keys[pygame.K_LEFT]:
                        ball_speed[0] = -dash_speed
                    elif keys[pygame.K_RIGHT]:
                        ball_speed[0] = dash_speed
                    elif keys[pygame.K_UP]:
                        ball_speed[1] = -dash_speed
                    dash_timer = dash_cooldown

        # Get keys pressed
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            ball_acceleration[0] = -move_speed
        elif keys[pygame.K_RIGHT]:
            ball_acceleration[0] = move_speed
        else:
            ball_acceleration[0] = 0

        # Update ball position and speed
        ball_speed[0] += ball_acceleration[0]
        ball_pos[0] += ball_speed[0]
        ball_pos[1] += ball_speed[1]

        # Apply gravity
        ball_speed[1] += gravity

        # Apply friction
        ball_speed[0] *= friction
        ball_speed[1] *= friction

        # Collision with platforms
        for platform in platforms:
            if platform[0] < ball_pos[0] < platform[0] + platform_width:
                if platform[1] <= ball_pos[1] + ball_size <= platform[1] + platform_height:
                    ball_pos[1] = platform[1] - ball_size
                    ball_speed[1] = 0
                    jumps_left = 2

        # Move platforms down
        for platform in platforms:
            platform[1] += platform_speed

        # Remove platforms that are below the screen
        platforms = [platform for platform in platforms if platform[1] < screen_height]

        # Check if ball touches the ground
        if ball_pos[1] >= screen_height:
            running = False
            game_over_screen(score)
            return

        # Dash cooldown timer
        if dash_timer > 0:
            dash_timer -= 1

        # Spawn new platforms periodically
        if spawn_timer > 25:
            spawn_platform(platforms)
            spawn_timer = 0
        else:
            spawn_timer += 1

        # Update score every second
        score_timer += 1
        if score_timer >= 6:  # 60 frames = 1 second at 60 FPS
            score += 1
            score_timer = 0

        # Clear screen
        screen.fill(black)

        # Draw platforms
        for platform in platforms:
            pygame.draw.rect(screen, platform_color, (*platform, platform_width, platform_height))

        # Draw ball
        pygame.draw.circle(screen, ball_color, ball_pos, ball_size)

        # Draw score
        score_display = score_font.render(f"Score: {score}", True, white)
        screen.blit(score_display, (10, 10))

        # Update display
        pygame.display.flip()

        # Cap the frame rate
        clock.tick(60)

# Start the game
main()
pygame.quit()
