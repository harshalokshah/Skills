import random

def print_maze(maze, player_position):
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if player_position == (row, col):
                print("P ", end="")
            else:
                print(maze[row][col], end="")
        print()

def generate_maze(rows, cols):
    maze = []
    for row in range(rows):
        maze.append([])
        for col in range(cols):
            if row == 0 or row == rows-1 or col == 0 or col == cols-1:
                maze[row].append("#")
            else:
                maze[row].append(" ")
    return maze

def place_treasure(maze):
    rows = len(maze)
    cols = len(maze[0])
    treasure_placed = False
    while not treasure_placed:
        row = random.randint(1, rows-2)
        col = random.randint(1, cols-2)
        if maze[row][col] == " ":
            maze[row][col] = "T"
            treasure_placed = True
    return (row, col)

def get_valid_moves(maze, player_position):
    row, col = player_position
    moves = []
    if row > 0 and maze[row-1][col] != "#":
        moves.append((row-1, col))
    if row < len(maze)-1 and maze[row+1][col] != "#":
        moves.append((row+1, col))
    if col > 0 and maze[row][col-1] != "#":
        moves.append((row, col-1))
    if col < len(maze[0])-1 and maze[row][col+1] != "#":
        moves.append((row, col+1))
    return moves

def play_game(maze, player_position, treasure_position):
    while player_position != treasure_position:
        print_maze(maze, player_position)
        valid_moves = get_valid_moves(maze, player_position)
        print("You can move to", valid_moves)
        move = input("Enter your move (row col): ")
        row, col = map(int, move.split())
        if (row, col) in valid_moves:
            player_position = (row, col)
        else:
            print("Invalid move")
    print_maze(maze, player_position)
    print("You found the treasure!")

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
maze = generate_maze(rows, cols)
player_position = (1, 1)
treasure_position = place_treasure(maze)
play_game(maze, player_position, treasure_position)
