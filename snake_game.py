import sys
import random
import pygame
from pygame.locals import *

# Configuration
CELL_SIZE = 30
GRID_WIDTH = 30
GRID_HEIGHT = 25
WINDOW_WIDTH = CELL_SIZE * GRID_WIDTH
WINDOW_HEIGHT = CELL_SIZE * GRID_HEIGHT
FPS_START = 8
FPS_INCREASE = 0.5

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 50, 50)
GREEN = (40, 180, 40)
DARK_GREEN = (20, 120, 20)
GRAY = (100, 100, 100)


def draw_text(surface, text, size, x, y, color=WHITE, center=False):
    font = pygame.font.SysFont(None, size)
    img = font.render(text, True, color)
    rect = img.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    surface.blit(img, rect)


class SnakeGame:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Snake - Pygame')
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.reset()

    def reset(self):
        self.direction = (1, 0)
        mid_x = GRID_WIDTH // 2
        mid_y = GRID_HEIGHT // 2
        self.snake = [(mid_x, mid_y), (mid_x - 1, mid_y), (mid_x - 2, mid_y)]
        self.score = 0
        self.fps = FPS_START
        self.generate_food()
        self.game_over = False
        self.paused = False

    def generate_food(self):
        while True:
            pos = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            if pos not in self.snake:
                self.food = pos
                return

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key == K_p:
                    self.paused = not self.paused
                if self.game_over:
                    if event.key == K_r:
                        self.reset()
                    continue

                # Arrow keys and WASD
                if event.key in (K_UP, K_w) and self.direction != (0, 1):
                    self.direction = (0, -1)
                elif event.key in (K_DOWN, K_s) and self.direction != (0, -1):
                    self.direction = (0, 1)
                elif event.key in (K_LEFT, K_a) and self.direction != (1, 0):
                    self.direction = (-1, 0)
                elif event.key in (K_RIGHT, K_d) and self.direction != (-1, 0):
                    self.direction = (1, 0)

    def update(self):
        if self.paused or self.game_over:
            return

        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # Check wall collision
        nx, ny = new_head
        if nx < 0 or nx >= GRID_WIDTH or ny < 0 or ny >= GRID_HEIGHT:
            self.game_over = True
            return

        # Check self collision
        if new_head in self.snake:
            self.game_over = True
            return

        # Move snake
        self.snake.insert(0, new_head)

        # Eat food
        if new_head == self.food:
            self.score += 1
            self.fps += FPS_INCREASE
            self.generate_food()
        else:
            self.snake.pop()

    def draw_grid(self):
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, GRAY, (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, GRAY, (0, y), (WINDOW_WIDTH, y))

    def draw(self):
        self.screen.fill(BLACK)

        # Draw food
        fx, fy = self.food
        food_rect = pygame.Rect(fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, RED, food_rect)

        # Draw snake
        for i, (x, y) in enumerate(self.snake):
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if i == 0:
                pygame.draw.rect(self.screen, GREEN, rect)
            else:
                pygame.draw.rect(self.screen, DARK_GREEN, rect)

        # HUD
        draw_text(self.screen, f"Score: {self.score}", 24, 10, 10)
        if self.paused:
            draw_text(self.screen, "PAUSED", 48, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2, color=WHITE, center=True)
        if self.game_over:
            draw_text(self.screen, "GAME OVER", 64, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 40, color=RED, center=True)
            draw_text(self.screen, f"Final Score: {self.score}", 32, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 10, color=WHITE, center=True)
            draw_text(self.screen, "Press R to restart", 24, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50, color=WHITE, center=True)

        pygame.display.flip()

    def run(self):
        while True:
            self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(self.fps)


if __name__ == "__main__":
    game = SnakeGame()
    game.run()
