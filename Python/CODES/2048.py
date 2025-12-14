import random
import pygame

# Constants
CELL_SIZE = 100
CELL_PADDING = 10
GRID_SIZE = CELL_SIZE * 4 + CELL_PADDING * 5
WIDTH = GRID_SIZE
HEIGHT = GRID_SIZE + 100
FPS = 60
KEY_REPEAT_DELAY = 150

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2048 Game")
font = pygame.font.SysFont("Arial", 32)
clock = pygame.time.Clock()

# Helper functions
def new_game():
    board = [[0] * 4 for _ in range(4)]
    add_new_tile(board)
    add_new_tile(board)
    return board

def add_new_tile(board):
    empty_cells = [(i, j) for i in range(4) for j in range(4) if board[i][j] == 0]
    if not empty_cells:
        return False
    row, col = random.choice(empty_cells)
    board[row][col] = 2 if random.random() < 0.9 else 4
    return True

def slide_left(board):
    moved = False
    for row in board:
        new_row = [c for c in row if c != 0]
        new_row += [0] * (4 - len(new_row))
        for i in range(len(new_row) - 1):
            if new_row[i] == new_row[i+1]:
                new_row[i] *= 2
                new_row[i+1] = 0
        new_row = [c for c in new_row if c != 0]
        new_row += [0] * (4 - len(new_row))
        if new_row != row:
            moved = True
        row[:] = new_row
    return moved

def slide_right(board):
    reverse_board(board)
    moved = slide_left(board)
    reverse_board(board)
    return moved

def slide_up(board):
    transpose_board(board)
    moved = slide_left(board)
    transpose_board(board)
    return moved

def slide_down(board):
    transpose_board(board)
    reverse_board(board)
    moved = slide_left(board)
    reverse_board(board)
    transpose_board(board)
    return moved

def reverse_board(board):
    for row in board:
        row.reverse()

def transpose_board(board):
    for i in range(4):
        for j in range(i + 1, 4):
            board[i][j], board[j][i] = board[j][i], board[i][j]

def draw_cell(surface, x, y, value):
    cell_color = {
        0: GRAY,
        2: WHITE,
        4: (255, 255, 224),
        8: (255, 255, 192),
        16: (255, 255, 160),
        32: (255, 255, 128),
        64: (255, 255, 96),
        128: (255, 255, 64),
        256: (255, 255, 32),
        512: (255, 255, 0),
        1024: (255, 224, 0),
        2048: (255, 192, 0),
    }
    font_color = BLACK 
    pygame.draw.rect(surface, cell_color[value], (x, y, CELL_SIZE, CELL_SIZE))
    if value:
        font_surface = font.render(str(value), True, font_color)
        font_rect = font_surface.get_rect(center=(x+CELL_SIZE/2, y+CELL_SIZE/2))
        surface.blit(font_surface, font_rect)

def draw_board(board):
    for i in range(4):
        for j in range(4):
            x = CELL_PADDING + j * (CELL_SIZE + CELL_PADDING)
            y = CELL_PADDING + i * (CELL_SIZE + CELL_PADDING)
            value = board[i][j]
            draw_cell(screen, x, y, value)

def draw_score(score):
    score_surface = font.render(f"Score: {score}", True, BLACK)
    score_rect = score_surface.get_rect(midtop=(WIDTH/2, GRID_SIZE+10))
    screen.blit(score_surface, score_rect)

def game_over(board):
    for row in board:
        if 0 in row:
            return False
        for i in range(3):
            if row[i] == row[i+1]:
                return False
    for j in range(4):
        for i in range(3):
            if board[i][j] == board[i+1][j]:
                return False
    return True

def main():
    board = new_game()
    score = 0
    key_repeat_delay_counter = 0
    key_repeat_rate = 20
    game_over_flag = False

    while True:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if not game_over_flag:
                    if event.key == pygame.K_LEFT:
                        if slide_left(board):
                            add_new_tile(board)
                            score += sum(row.count(0) for row in board)
                            key_repeat_delay_counter = 0
                    elif event.key == pygame.K_RIGHT:
                        if slide_right(board):
                            add_new_tile(board)
                            score += sum(row.count(0) for row in board)
                            key_repeat_delay_counter = 0
                    elif event.key == pygame.K_UP:
                        if slide_up(board):
                            add_new_tile(board)
                            score += sum(row.count(0) for row in board)
                            key_repeat_delay_counter = 0
                    elif event.key == pygame.K_DOWN:
                        if slide_down(board):
                            add_new_tile(board)
                            score += sum(row.count(0) for row in board)
                            key_repeat_delay_counter = 0
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()

        # Update
        game_over_flag = game_over(board)

        # Draw
        screen.fill(WHITE)
        draw_board(board)
        draw_score(score)
        if game_over_flag:
            game_over_surface = font.render("Game Over!", True, BLACK)
            game_over_rect = game_over_surface.get_rect(center=(WIDTH/2, GRID_SIZE/2))
            screen.blit(game_over_surface, game_over_rect)
            pygame.display.update()
            pygame.time.wait(3000) # wait 3 seconds
            pygame.quit()
            quit()

        pygame.display.update()

        # Key repeat delay
        if key_repeat_delay_counter < KEY_REPEAT_DELAY:
            key_repeat_delay_counter += clock.tick(FPS)
        else:
            key_repeat_delay_counter = 0
            pygame.key.set_repeat(1000//FPS, key_repeat_rate)

main()
