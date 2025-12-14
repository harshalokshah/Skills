import pygame
import random
import tkinter as tk
from tkinter import messagebox

# Initialize Pygame
pygame.init()

# Set the size of the window and the size of each cell in the maze
window_size = (600, 600)
player_size = 20

# Set the colors of the player and the background
player_color = (0, 0, 255)
background_color = (255, 255, 255)

# Set the font and font size for the text display
font = pygame.font.Font(None, 36)

# Set the starting position of the player
player_x = 0
player_y = 0

# Define a function to randomly generate the maze using a recursive backtracking algorithm
def generate_maze(maze, walls, x, y):
    # Mark the current cell as visited
    maze[y][x] = True
    # Define the directions to visit neighboring cells
    directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
    # Randomly shuffle the order of the directions
    random.shuffle(directions)
    # Visit each neighboring cell
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        # Check if the neighboring cell is within the maze boundaries
        if 0 <= nx < len(maze[0]) and 0 <= ny < len(maze) and not maze[ny][nx]:
            # Remove the wall between the current cell and the neighboring cell
            if dx == 1:
                walls[y][x][1] = False
                walls[ny][nx][3] = False
            elif dy == 1:
                walls[y][x][2] = False
                walls[ny][nx][0] = False
            elif dx == -1:
                walls[y][x][3] = False
                walls[ny][nx][1] = False
            else:
                walls[y][x][0] = False
                walls[ny][nx][2] = False
            # Recursively call the function with the neighboring cell's coordinates
            generate_maze(maze, walls, nx, ny)

# Create the window
window = pygame.display.set_mode(window_size)

# Set the caption of the window
pygame.display.set_caption("Maze Game")

# Set the clock to control the frame rate
clock = pygame.time.Clock()

# Create the maze and the walls array
maze_width = window_size[0] // player_size
maze_height = window_size[1] // player_size
maze = [[False for x in range(maze_width)] for y in range(maze_height)]
walls = [[[True for z in range(4)] for x in range(maze_width)] for y in range(maze_height)]

# Generate the maze
generate_maze(maze, walls, 0, 0)

# Define the winning position
winning_pos = (random.randint(0, maze_width - 1), random.randint(0, maze_height - 1))

# Create a list to store the path of the maze
maze_path = []

# Start the game loop
game_running = True
while game_running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_running = False
        elif event.type == pygame.KEYDOWN:
            # Move the player if an arrow key is pressed
            if event.key == pygame.K_UP and not walls[player_y][player_x][0]:
                player_y -= 1
                maze_path.append((player_x, player_y+1))
            elif event.key == pygame.K_RIGHT and not walls[player_y][player_x][1]:
                player_x += 1
                maze_path.append((player_x-1, player_y))
            elif event.key == pygame.K_DOWN and not walls[player_y][player_x][2]:
                player_y += 1
                maze_path.append((player_x, player_y-1))
            elif event.key == pygame.K_LEFT and not walls[player_y][player_x][3]:
                player_x -= 1
                maze_path.append((player_x+1, player_y))

    # Fill the window with the background color
    window.fill(background_color)


    # Draw the maze
    for y in range(len(maze)):
        for x in range(len(maze[0])):
            rect = pygame.Rect(x * player_size, y * player_size, player_size, player_size)
            if walls[y][x][0]:
                pygame.draw.line(window, (0, 0, 0),
                                                     (rect.left, rect.top), (rect.right, rect.top))
            if walls[y][x][1]:
                pygame.draw.line(window, (0, 0, 0), (rect.right, rect.top),
                    (rect.right, rect.bottom))
            if walls[y][x][2]:
                pygame.draw.line(window, (0, 0, 0), (rect.right, rect.bottom),
                    (rect.left, rect.bottom))
            if walls[y][x][3]:
                pygame.draw.line(window, (0, 0, 0), (rect.left, rect.bottom),
                    (rect.left, rect.top))

   # Draw the path of the maze
    for i in range(len(maze_path) - 1):
        start_pos = (maze_path[i][0] * player_size + player_size//2, maze_path[i][1] * player_size + player_size//2)
        end_pos = (maze_path[i+1][0] * player_size + player_size//2, maze_path[i+1][1] * player_size + player_size//2)
        pygame.draw.line(window,'black', start_pos, end_pos, player_size//3)

    
   # Highlight the winning position
    winning_rect = pygame.Rect(winning_pos[0] * player_size, winning_pos[1] * player_size, player_size, player_size)
    pygame.draw.rect(window, 'red', winning_rect)

    # Draw the player
    player_rect = pygame.Rect(player_x * player_size, player_y * player_size, player_size, player_size)
    pygame.draw.rect(window, player_color, player_rect)

    # Check if the player has reached the winning position
    if player_x == winning_pos[0] and player_y == winning_pos[1]:
        # Display a message that the player has won
        text = font.render("You Win!", True, (0, 0, 0))
        text_rect = text.get_rect(center=(window_size[0]//2, window_size[1]//2))
        window.blit(text, text_rect)

        # Show a dialog box asking the player to play again or quit
        root = tk.Tk()
        root.withdraw()
        result = messagebox.askquestion("Congratulations!", "Do you want to play again?")

        # Check the result of the dialog box and either reset or quit the game
        if result == 'yes':
            player_x = 0
            player_y = 0
            winning_pos = (random.randint(0, maze_width - 1), random.randint(0, maze_height - 1))
            maze_path=[]
            
        else:
            game_running = False



    # Update the display
    pygame.display.update()

    # Control the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
