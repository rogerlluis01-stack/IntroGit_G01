"""
Connect 4 — Template for Lab2 (Introduction to Programming)

Submission:
- Single python file: PNNN_TNN_P3_U1_U2.py
- Must run locally with: `python PNNN_TNN_P2_U1_U2.py`

Restrictions / Style rules:
- Requires pygame (install with `pip install pygame` if not already there)
- Yes `list`, `tuple`. No `class`, no `dict` or any structure we haven't seen in class
- This time we don't provide the signature of any function. You decide the structure of the program!
- All functions should receive the information they need as parameters, no global variables!
- For this reason, you might need to define some variable in the main function, before starting the main loop
- The rendering section is fully fucntional and provided in the main loop; there's no need to change it
- But you will need to add all the game logic

Anti-AI-copy/paste control:
- You must be able to explain to the professor all your code
- You must be able to explain specific sections of your program to the professor to verify your understanding

What code is provided:
A simple but fully functional view in pygame so students can focus on the model and the game logic.
The view pygame part:
- draws the empty board
- maps mouse clicks in the top strip to a column index for detecting a col from user
- draws a token on a specific (col,row) when asked
All the logic needs to be implemented by the students

What you need to implement:
Inside main():
- before entering the main loop and before initializing pygame call get_config() and ask user if modifying conditions
- within the main loop, you need to implement all the game logic
- DO IT ALL IN A WELL-STRUCTURED WAY
- DEFINE AND CALL AS MANY FUNCTIONS AS YOU THINK CONVENIENT

Outside main:
define all the functions that are called:
- for configuration (get_config() and called from there)
- for handling all the game logic
"""

import sys
import pygame
from random import randint

# =========================
# Board & UI configuration
# =========================

# no need to change any constant here - you can do it at your own risk
# if changing any of these options in get_config(), create a new variable - don't overwrite any constant
COLS = 7
ROWS = 6
CELL_SIZE = 100            # pixels per cell
GRID_LINE = 6              # thickness of the board grid lines
PADDING = 40               # outer padding around the board
TOKEN_MARGIN = 10          # inner margin within a cell for token radius
SELECT_STRIP_HEIGHT = 60   # clickable strip above the board for column selection

WIDTH = PADDING * 2 + COLS * CELL_SIZE
HEIGHT = PADDING * 2 + ROWS * CELL_SIZE + SELECT_STRIP_HEIGHT

# Some predefined Colors (RGB)
# You can create your own if you want (do it from get_config())
BG = (20, 24, 28)
BOARD_BG = (35, 60, 120)
GRID_COLOR = (15, 35, 85)
EMPTY_COLOR = (12, 16, 22)
RED = (220, 50, 47)
YELLOW = (253, 216, 53)
WHITE = (240, 240, 240)

# =========================
# Geometry (view-only)
# =========================
# better not touch anything
BOARD_LEFT = PADDING
BOARD_TOP = PADDING + SELECT_STRIP_HEIGHT
BOARD_WIDTH = COLS * CELL_SIZE
BOARD_HEIGHT = ROWS * CELL_SIZE

# =========================
# Globals (view-only)
# =========================
screen = None   # for pygame

# =========================
# Write your functions here !!!!!!!!
# =========================w_

# Part 1: Configuration (called before starting the main loop)

def get_config() -> tuple[bool, tuple[int, int, int], tuple[int, int, int]]:
    """ TODO STUDENTS: Currently does NOTHING. Should ask user if modifying conditions, such as:
    - 2 humans or human vs. machine
    - players' 2 colors
    - board size (optional)
    - whatever else you want ... (optional)
        
    Should return whatever has changed (do NOT use global variables)

    You are VERY encouraged to reuse functions from lab2, whenever possible, such as:
    * ask_yes_no()
    * read_int_in_range()
    * read_int_in_range_w_default()
    * change_colors()
    * read_color()
    """
    # TODO: add all the code needed
    
    if not ask_yes_no("Do you want to change the game parameters?"):
        return False, RED, YELLOW  # default values
    
    vs_machine = ask_yes_no("Do you want to play against the machine?")
    p1_color, p2_color = change_colors()

    return vs_machine, p1_color, p2_color

# define here all extra functions needed for config
# keep things clean, clear and well structured
def ask_yes_no(prompt: str) -> bool:

    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer == "y" or answer == "yes":
            return True
        if answer == "n" or answer == "no":
            return False
        print("Please answer y/n.")


def read_int_in_range_w_default(prompt: str, low: int, high: int, default_val: int) -> int:

    while True:
        text = input(f"{prompt} from {low} to {high} (ENTER = {default_val}): ").strip()
        if text == "":
            return default_val
        try:
            value = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"The value must be between {low} and {high}.")

def read_int_in_range(prompt: str, low: int, high: int) -> int:  
    while True:
        text = input(f"{prompt} from {low} to {high}: ").strip()
        try:
            value = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"The value must be between {low} and {high}.")
#for colors (there is no default value for colors)

def read_color(prompt: str) -> tuple[int, int, int]:
   
    print(f"Enter the {prompt} color:")
    r = read_int_in_range("Red", 0, 255)
    g = read_int_in_range("Green", 0, 255)
    b = read_int_in_range("Blue", 0, 255)
    return r, g, b

def change_colors() -> tuple[tuple[int, int, int], tuple[int, int, int]]:

    if not ask_yes_no("Do you want to change the colors?"):
        return RED, YELLOW  # default colors

    p1_color = read_color("player 1")
    p2_color = read_color("player 2")
    while p2_color == p1_color:
        print("Both players can't have the same color.")
        p2_color = read_color("player 2")
    return p1_color, p2_color

# ==============================================
# Part 2: Game logic (called from the main loop)

def create_board(rows: int, cols: int) :
    #create an empty board with the given number of rows and columns
    board = []
    for r in range(rows):
        row = []
        for c in range(cols):
            row.append(0)
        board.append(row)
    return board

def column_has_space(board: list, col: int) -> bool:
    #if the top row is empty then the column has space
    return board[0][col] == 0

def bottomest_empty_row(board: list, col: int) -> int:
    row = len(board) - 1  # we check from the bottom row going up
    while row >= 0:
        if board[row][col] == 0:
            return row # returns the bottomest empty position in the column 
        row = row - 1
    return -1 # the column is full

def board_full(board: list) -> bool:
    # in case of draw
    for col in range(len(board[0])):
        if column_has_space(board, col):
            return False
    return True

def other_player(player: int) -> int:
    return 3 - player

def player_color(player: int, p1_color: tuple, p2_color: tuple) -> tuple:
    if player == 1:
        return p1_color
    return p2_color


def play_move(board: list, col: int, player: int, p1_color: tuple, p2_color: tuple) -> int:
    #we drop the piece inthe column after confirming that it has space then return the row where it was placed
    row = bottomest_empty_row(board, col)
    board[row][col] = player     # updating the board                               
    place_piece(col, row, player_color(player, p1_color, p2_color))  # painting the piece on the board
    return row

def count_in_direction(board: list, row: int, col: int, d_row: int, d_col: int, player: int) -> int:
    # how many tokens of the player are consecutively alligned in a specific direction
    rows = len(board)
    cols = len(board[0])
    count = 0
    r = row + d_row
    c = col + d_col
    while 0 <= r < rows and 0 <= c < cols and board[r][c] == player:
        #checking if the next cell is in the board and placed by the same player
        count += 1
        r = r + d_row
        c = c + d_col
    return count

def win(board: list, row: int, col: int, player: int) -> bool:
    # verify if the last piece placed garentees the player a win (4 or more alligned)
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]   #4 directions (horizontal, vertical, 2 diagonals) 
    for d_row, d_col in directions:
        total = 1 + count_in_direction(board, row, col, d_row, d_col, player) + count_in_direction(board, row, col, -d_row, -d_col, player)
        # we count the tokens on both sides and add the new token itself (+1)
        if total >= 4:
            return True
    return False

def check_game_over(board: list, row: int, col: int, player: int) -> bool:
    # check if the game is over (win or draw) and show the result in the console and in the window title
    if win(board, row, col, player):
        message = f"player {player} wins!"
    elif board_full(board):
        message = "It's a draw! The board is full."
    else:
        return False

    print(message)
    pygame.display.set_caption(f"Connect 4 - {message}")
    return True

# the machine vs player
def valid_columns(board: list) -> list:
    # return a list of valid columns (those that have space) for the machine to choose from
    cols = []
    for col in range(len(board[0])):
        if column_has_space(board, col):
            cols.append(col)
    return cols

def find_column(board: list, player: int) -> int:
    # looks for a column that garentees a win 
    for col in valid_columns(board):
        row = bottomest_empty_row(board, col)
        board[row][col] = player          # check the move
        wins = win(board, row, col, player)
        board[row][col] = 0               # undo the move
        if wins:
            return col
    return -1

def machine_choice(board: list, player: int) -> int:
    col = find_column(board, player) # checking if the machine has the option to win with one move
    if col != -1:
        return col

    col = find_column(board, other_player(player)) # checking if the player can win with his next move to block it
    if col != -1:
        return col
    # if the machine cant win or block the player from winning it just picks a random available column
    options = valid_columns(board)
    return options[randint(0, len(options) - 1)]




# Define as many functions as you esteem convenient, 
# in order to keep things clean, clear and well structured

# ========================================
# View helpers - No need to change anything
# ========================================

def cell_center(col, row):
    """Return pixel-center (x, y) of a given cell."""
    x = BOARD_LEFT + col * CELL_SIZE + CELL_SIZE // 2
    y = BOARD_TOP + row * CELL_SIZE + CELL_SIZE // 2
    return x, y

def draw_board():
    """Draw the board shell (background + selection strip + empty holes)."""
    # Background
    screen.fill(BG)

    # Selection strip (top)
    sel_rect = pygame.Rect(PADDING, PADDING, BOARD_WIDTH, SELECT_STRIP_HEIGHT)
    pygame.draw.rect(screen, (50, 50, 55), sel_rect, border_radius=10)
    # Column markers in the strip
    for c in range(COLS):
        cx = BOARD_LEFT + c * CELL_SIZE + CELL_SIZE // 2
        cy = PADDING + SELECT_STRIP_HEIGHT // 2
        pygame.draw.circle(screen, WHITE, (cx, cy), 8)

    # Board background rectangle
    board_rect = pygame.Rect(BOARD_LEFT, BOARD_TOP, BOARD_WIDTH, BOARD_HEIGHT)
    pygame.draw.rect(screen, BOARD_BG, board_rect, border_radius=16)

    # Grid holes (empty)
    token_radius = (CELL_SIZE // 2) - TOKEN_MARGIN
    for row in range(ROWS):
        for col in range(COLS):
            cx, cy = cell_center(col, row)
            pygame.draw.circle(screen, GRID_COLOR, (cx, cy), token_radius + GRID_LINE // 2)
            pygame.draw.circle(screen, EMPTY_COLOR, (cx, cy), token_radius)

    pygame.display.flip()

def place_piece(col:int, row:int, color:tuple) -> bool: 
    """ View-only draw: paint a token at (col,row) with the given color (R,G,B).
    Returns True if (col,row) is within bounds and draws; False otherwise.

    No occupancy checks, no gravity, no turn handling. Your model decides validity,
    then calls this function to reflect the change visually. """
    if screen is None:
        return False
    if not (0 <= col < COLS and 0 <= row < ROWS):
        return False

    cx, cy = cell_center(col, row)
    token_radius = (CELL_SIZE // 2) - TOKEN_MARGIN
    pygame.draw.circle(screen, color, (cx, cy), token_radius)
    pygame.draw.circle(screen, WHITE, (cx, cy), token_radius, width=2)
    pygame.display.flip()
    return True

def sel_column(mouse_pos):
    """Map a mouse position to a column index only within the top selection strip.
    Returns None if outside. No game logic here."""
    # checks that the mouse click in the top selection strip
    x, y = mouse_pos
    if not (PADDING <= x <= PADDING + BOARD_WIDTH and PADDING <= y <= PADDING + SELECT_STRIP_HEIGHT):
        return None
    
    # checks column validity
    col = (x - BOARD_LEFT) // CELL_SIZE
    if 0 <= col < COLS:
        return col
    else: 
        return None

def handle_mouse_click(mouse_pos):
    """Minimal handler: we only care for mouse clicks inside the strip 
    and just call sel_col() to check it """
    return sel_column(mouse_pos)


# =========================
# Main (event-driven, blocking wait, No FPS)
# =========================

def main():
    """TODO STUDENTS: You will need to add things here, 
    for user config (before the main loop)
    and for handling all the game logic (within the main loop) """
    global screen

    vs_machine, p1_color, p2_color = get_config()
    board = create_board(ROWS, COLS)   # ROWS x COLS matrix full of zeros
    player = 1                         # player 1 always starts
    game_over = False
             
    # starting pygame - No need to touch anthing here
    pygame.init()
    pygame.display.set_caption("Connect 4 Basic")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    # Allow only the minimal set of events
    pygame.event.set_allowed([pygame.QUIT, pygame.MOUSEBUTTONDOWN])
    draw_board() # the board is drawn at the start

    running = True
    while running:
        event = pygame.event.wait()  # blocks until an event arrives
        # we only consider 2 events: QUIT (closing the window) and 
        # MOUSEBUTTONDOWN on the top area of the window, for choosing a column
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_over:
            col = handle_mouse_click(event.pos) # returns col number or None
            if col is not None: # player has clicked choosing a column

                if not column_has_space(board, col):
                    print("That column is full, choose another one.")
                else:
                    row = play_move(board, col, player, p1_color, p2_color)
                    game_over = check_game_over(board, row, col, player)
                    
                    if not game_over:
                        player = other_player(player)
                        if vs_machine:
                            pygame.time.wait(400)   # small additional pause 
                            col = machine_choice(board, player)
                            row = play_move(board, col, player, p1_color, p2_color)
                            print(f"The machine plays column {col}")
                            game_over = check_game_over(board, row, col, player)
                            player = other_player(player)
                            pygame.event.clear(pygame.MOUSEBUTTONDOWN)  # ignore clicks made while waiting

                       


    pygame.quit()
    sys.exit(0)

if __name__ == "__main__":
    main()