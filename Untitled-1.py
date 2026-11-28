# Part 1: Configuration (called before starting the main loop)

def get_config():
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
        return False, RED, YELLOW, board  # default values
    
    vs_machine = ask_yes_no("Do you want to play against the machine?")
    p1_color, p2_color = change_colors()
    #board_size
    cols = read_int_in_range_w_default("columns number",4, 10, COLS)
    rows = read_int_in_range_w_default("rows number",4, 10, ROWS)
    board = [[0 for j in range(cols)] for i in range(rows)]   # create a COLSxROW matrix full of zeros
    return vs_machine, p1_color, p2_color, board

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
    return p1_color, p2_color

# ==============================================
# Part 2: Game logic (called from the main loop)

# Define as many functions as you esteem convenient, 
# in order to keep things clean, clear and well structured