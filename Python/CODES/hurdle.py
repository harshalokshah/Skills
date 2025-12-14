import pygame
import random

# initialize Pygame
pygame.init()

# define window size
window_width = 800
window_height = 600

# create window
game_display = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption('Hurdle Race Game')

# define colors
white = (255, 255, 255)
black = (0, 0, 0)

# define font
font = pygame.font.SysFont(None, 25)

# define player
player_width = 50
player_height = 50
player_x = window_width * 0.1
player_y = window_height * 0.5
player_speed = 40

# define hurdle
hurdle_width = 50
hurdle_height = 50
hurdle_x = window_width
hurdle_y = random.randint(0, window_height - hurdle_height)
hurdle_speed = 1

# define score
score = 0

# define function to draw text on screen
def message_to_screen(msg, color):
    screen_text = font.render(msg, True, color)
    game_display.blit(screen_text, [window_width / 2, window_height / 2])

# define function to draw player
def player(player_x, player_y):
    pygame.draw.rect(game_display, black, [player_x, player_y, player_width, player_height])

# define function to draw hurdle
def hurdle(hurdle_x, hurdle_y):
    pygame.draw.rect(game_display, black, [hurdle_x, hurdle_y, hurdle_width, hurdle_height])

# game loop
game_exit = False
while not game_exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_exit = True

        # move player
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                player_y -= player_speed
            elif event.key == pygame.K_DOWN:
                player_y += player_speed

    # move hurdle
    hurdle_x -= hurdle_speed

    # reset hurdle if it goes off screen
    if hurdle_x < -hurdle_width:
        hurdle_x = window_width
        hurdle_y = random.randint(0, window_height - hurdle_height)

    # check collision with player
    if player_x + player_width > hurdle_x and player_x < hurdle_x + hurdle_width:
        if player_y + player_height > hurdle_y and player_y < hurdle_y + hurdle_height:
            game_exit = True

    # update score
    if hurdle_x == player_x:
        score += 1

    # draw background
    game_display.fill(white)

    # draw player
    player(player_x, player_y)

    # draw hurdle
    hurdle(hurdle_x, hurdle_y)

    # draw score
    message_to_screen('Score: ' + str(score), black)

    # update display
    pygame.display.update()

# quit Pygame
pygame.quit()
quit()
