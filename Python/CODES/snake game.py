import pygame
import random

# Define colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Set the dimensions of the screen
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Set the size of the grid
CELL_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH / CELL_SIZE
GRID_HEIGHT = SCREEN_HEIGHT / CELL_SIZE

# Initialize Pygame
pygame.init()

# Set the size of the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Set the caption of the screen
pygame.display.set_caption("Snake Game")

# Set the clock
clock = pygame.time.Clock()

# Define the Snake class
class Snake:
    def __init__(self):
        self.x = GRID_WIDTH / 2
        self.y = GRID_HEIGHT / 2
        self.dx = 1
        self.dy = 0
        self.body = []
        self.length = 1

    def move(self):
        self.x += self.dx
        self.y += self.dy

        if self.x < 0:
            self.x = GRID_WIDTH - 1
        elif self.x > GRID_WIDTH - 1:
            self.x = 0

        if self.y < 0:
            self.y = GRID_HEIGHT - 1
        elif self.y > GRID_HEIGHT - 1:
            self.y = 0

        self.body.insert(0, (self.x, self.y))
        if len(self.body) > self.length:
            self.body.pop()

    def grow(self):
        self.length += 1
        return (self.body[-1][0] - self.dx, self.body[-1][1] - self.dy)


    def draw(self):
        for x, y in self.body:
            pygame.draw.rect(screen, WHITE, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))

# Define the Food class
class Food:
    def __init__(self, x, y, vel_x, vel_y):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
   
    def update(self):
        # update position based on velocity
        self.x += self.vel_x
        self.y += self.vel_y
        
        # check if food has gone off-screen and wrap around
        if self.x < 0:
            self.x = GRID_WIDTH - 1
        elif self.x > GRID_WIDTH - 1:
            self.x = 0

        if self.y < 0:
            self.y = GRID_HEIGHT - 1
        elif self.y > GRID_HEIGHT - 1:
            self.y = 0

    def draw(self):
        pygame.draw.rect(screen, RED, (self.x * CELL_SIZE, self.y * CELL_SIZE, CELL_SIZE, CELL_SIZE))


# Create the Snake and Food objects
snake = Snake()
food = Food(random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1), random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5))

# Set the initial score
score = 0

# Set the initial game state
game_over = False

# Start the game loop
while not game_over:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                snake.dx = -1
                snake.dy = 0
            elif event.key == pygame.K_RIGHT:
                snake.dx = 1
                snake.dy = 0
            elif event.key == pygame.K_UP:
                snake.dx = 0
                snake.dy = -1
            elif event.key == pygame.K_DOWN:
                snake.dx = 0
                snake.dy = 1

    # Move the Snake
    snake.move()

    # Check if the Snake has collided with itself
    if (snake.x, snake.y) in snake.body[1:]:
        game_over = True

    # Update the food position
    food.update()

    # Check if the Snake has collided with the Food
    if int(snake.x) == round(food.x) and int(snake.y) == round(food.y):
        snake.grow()
        food.update()
        score += 10
        food_x, food_y = snake.x, snake.y
        while (food_x, food_y) in snake.body:
            food_x = random.randint(0, GRID_WIDTH - 1)
            food_y = random.randint(0, GRID_HEIGHT - 1)
        food.x, food.y = food_x, food_y
        food.vel_x = random.uniform(-0.5, 0.5)
        food.vel_y = random.uniform(-0.5, 0.5)
        dx = random.choice([-1, 1])
        dy = random.choice([-1, 1])
        
    # Clear the screen
    screen.fill(BLACK)

    # Draw the Snake and Food
    snake.draw()
    food.draw()

    # Draw the score
    font = pygame.font.Font(None, 36)
    text = font.render("Score: " + str(score), 1, WHITE)
    screen.blit(text, (10, 10))

    # Update the display
    pygame.display.update()

    # Set the framerate
    clock.tick(10)

# Quit the game
pygame.quit()
print(score)
