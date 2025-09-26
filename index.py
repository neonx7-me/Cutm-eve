import pygame
import random

# Initialize Pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Color Change Event")

# Define colors
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 105, 180)]

# Sprite class
class Sprite:
    def __init__(self, x, y, color):
        self.rect = pygame.Rect(x, y, 50, 50)
        self.color = color

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)

    def change_color(self):
        self.color = random.choice(colors)

# Create two sprites
sprite1 = Sprite(150, 175, (255, 0, 0))  # Red
sprite2 = Sprite(400, 175, (0, 0, 255))  # Blue

# Main loop
running = True
while running:
    screen.fill((30, 30, 30))  # Background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Custom event: press SPACE to change colors
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                sprite1.change_color()
                sprite2.change_color()

    # Draw sprites
    sprite1.draw(screen)
    sprite2.draw(screen)

    pygame.display.flip()

pygame.quit()