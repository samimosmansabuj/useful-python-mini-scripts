import pygame
import sys

# Initialize pygame
pygame.init()

# Set the dimensions of the window
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Simple Pygame Example")

# Define colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Define the player's rectangle
player_width = 50
player_height = 50
player_x = width // 2 - player_width // 2
player_y = height // 2 - player_height // 2
player_speed = 5

# Create a clock object to control the frame rate
clock = pygame.time.Clock()

# Game loop
while True:
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Get key states (Pressed keys)
    keys = pygame.key.get_pressed()

    # Move player based on key press
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed
    if keys[pygame.K_UP]:
        player_y -= player_speed
    if keys[pygame.K_DOWN]:
        player_y += player_speed

    # Prevent player from going out of bounds
    player_x = max(0, min(player_x, width - player_width))
    player_y = max(0, min(player_y, height - player_height))

    # Fill the screen with white
    screen.fill(WHITE)

    # Draw the player (red rectangle)
    pygame.draw.rect(screen, RED, (player_x, player_y, player_width, player_height))

    # Update the display
    pygame.display.flip()

    # Set the frame rate (60 frames per second)
    clock.tick(60)
