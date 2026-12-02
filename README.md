# IntroProg_Lab3_P101_G01_U280997_U281018
Lab 3: Connect 4 Game Report

GitHub repository: https://github.com/rogerlluis01-stack/IntroGit_G01

Team and Contribution

Roger: the configuration menu, the machine opponent, and the rest of the report.

Maya: the game logic (creating the board, dropping tokens, and the win and draw checks), the GitHub repository, and the Problems and Solutions and Testing sections.

We tested the game and reviewed the final version together.

Overview of the Design

The program P101_G01_P3_U280997_U281018.py follows the three parts of the skeleton provided by the teachers. Part 1 is the configuration: before pygame starts, get_config() asks whether the user wants to play against the machine and whether they want to change the players' colours, and returns these three values to main(). Part 2 is the game logic, which keeps the state of the game and decides what happens after each move. Part 3 is the view (drawing the board and the tokens and detecting which column was clicked). It was given by the teachers and we did not modify it.

The board is stored as a list of lists with 6 rows of 7 integers, accessed as board[row][col]. A 0 means an empty cell, 1 is a token of player 1 and 2 is a token of player 2 or the machine. Row 0 is the top row, the same convention used by the view function place_piece(). The main loop waits for events, and every time the user clicks a column it checks the move, updates the board, draws the token, checks whether the game has ended and changes the turn. The program uses no global variables in the logic: everything is passed through parameters and return values, and the logic functions get the size of the board from len(board) and len(board[0]) instead of the constants.

Key Implementation Decisions
Dropping a Token

column_has_space() checks whether a column can still receive a token by looking only at its top cell, since a column is full exactly when that cell is occupied. find_free_row() starts at the bottom row and moves up until it finds an empty cell, which reproduces gravity. play_move() then writes the player's number in the board (the model) and calls place_piece() to paint the token (the view), so the model and what is shown on screen always match.

Checking for a Win

Instead of scanning the whole board after every move, is_winning_move() only checks the lines that pass through the token that was just placed, because a new four in a row must include it. For each of the four directions (horizontal, vertical and the two diagonals), count_in_direction() counts the consecutive tokens of the same player on one side of the new token, stopping at the edge of the board or at a different token. The function adds the counts of both sides plus one for the new token itself, and the move wins if the total is four or more. If nobody wins and board_is_full() finds that no column has space, the game ends in a draw.

Input Validation

We reused our Lab 2 functions. ask_yes_no() repeats the question until it gets a valid answer, ignoring capital letters and extra spaces, and read_int_in_range() uses try and except to make sure the input is an integer within the allowed range. read_color() uses it to read the red, green and blue components (0 to 255). change_colors() either keeps the default colours (red and yellow) or lets the user choose new ones, and it does not accept the same colour for both players, because the tokens could not be told apart.

Problems and Solutions
Creating and Naming the Repository

Our first git clone failed with "Repository not found", and the cd into the folder failed because the folder did not exist. The cause was that we tried to clone the repository before creating it on GitHub, since git clone only downloads a repository that already exists. We also had the two student IDs in the wrong order in the repository and file names. We created the repository on GitHub with the IDs in the correct order (U280997 first), cloned it again, and pushed the skeleton as the first commit.

Showing the Result at the End of the Game

The skeleton suggests stopping the loop with running = False when the game ends, but that closes the window immediately, so the players cannot see the final board. We added a game_over variable instead: when someone wins or the board is full, the result is printed in the console and shown in the window title, and further clicks are ignored until the user closes the window.

Clicks During the Machine's Turn

The program pauses briefly before the machine plays so that its move can be seen. While it waits, any click is stored by pygame and is processed afterwards as if it were the human's next move. We fixed this by clearing the pending mouse events after the machine has played.

Testing

We tested each function while writing it and then played full games in both modes. In the configuration menu we entered letters, empty input, decimals and numbers outside 0 to 255, and the program always asked again instead of crashing. We also tried choosing the same colour for both players. We tested wins in all four directions (horizontal, vertical and both diagonals) and wins at the edges of the board, and we checked that three in a row is not counted as a win. We filled a column to check that the program refuses another token there, filled the whole board to check the draw, and clicked outside the selection strip and after the end of the game to check that those clicks are ignored. Against the machine, we checked that it takes a winning move when it has one and blocks ours when we are about to win.

Optional Features
Machine Opponent

When the user chooses to play against the machine, it is always player 2. machine_choose_column() follows a simple strategy. First, it plays a column where it can win immediately. If there is none, it blocks the column where the human could win on their next move. Otherwise, it picks a random column that still has space. To test a column, find_winning_column() places a token on the board, checks whether it wins and then removes it again, so the real board is not changed.

Custom Colours

Players can choose their own token colours as RGB values before the game starts. The colours are passed to the functions that draw the tokens.

Use of AI Tools

We used Claude, an AI assistant, during this lab. We used it to set up the project (the Git commands to create, clone and push the repository, and to fix the "Repository not found" error) and to clear up doubts about the game logic, such as why the win check only needs to look at the lines through the last token and how the machine can test a move and then undo it. 
