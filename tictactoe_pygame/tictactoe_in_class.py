import pygame, sys
from constants import *
from tictactoe import *

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT)) # height is 600
pygame.display.set_caption("Tic Tac Toe")

# defining fonts
chip_font = pygame.font.Font(None, CHIP_FONT)  # Creating an object of class Font for x and o
game_over_font = pygame.font.Font(None, GAME_OVER_FONT) # font for end text

# initialize the board
board = initialize_board()
# board[1][1] = "x"   # still manual. we want to use mouse clicks to place the chip (down at while loop)
# board[2][2] = "o"
player = 1
chip = 'x'
game_over = False  # variable that manages the state.
winner = 0


# to create the grids
def draw_grid():
    # draw horizontal lines
    for i in range(1, BOARD_ROWS):
        pygame.draw.line(
            screen, # where to draw the line
            LINE_COLOR,
            (0, i * SQUARE_SIZE),
            (WIDTH, i* SQUARE_SIZE),
            LINE_WIDTH
        )

    # draw vertical lines
    for i in range(1, BOARD_COLS):
        pygame.draw.line(
            screen,
            LINE_COLOR,
            (i * SQUARE_SIZE, 0),
            (i * SQUARE_SIZE, HEIGHT),
            LINE_WIDTH
        )


# to draw chips
def draw_chip():
    # first need to render the character then you need to place it at a location
    # draws x on middle box.
    chip_x_surf = chip_font.render("x", 0, CROSS_COLOR )   # everything is in pixel so to smooth it out use a parameter called antialias.
    # chip_x_rect = chip_x_surf.get_rect(center = (300, 300))   # will place the object in a rectangular space given center
    # screen.blit(chip_x_surf, chip_x_rect)

    # draws o on the box in the middle on the left.
    chip_o_surf = chip_font.render("o", 0, CIRCLE_COLOR)
    # chip_o_rect = chip_o_surf.get_rect(center = (500, 300))  # don't want to have to specify the center. Want where the user clicks. file tictactoe holds the backend to be able to do that.
    # screen.blit(chip_o_surf, chip_o_rect)

    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            # first check if already has an element.
            if board[row][col] == "x":
                chip_x_rect = chip_x_surf.get_rect(center=(col * SQUARE_SIZE + SQUARE_SIZE/2, row * SQUARE_SIZE + SQUARE_SIZE/2))  # 100 (aka square size) times the row or col will give the center value and not list index value
                screen.blit(chip_x_surf, chip_x_rect)
            elif board[row][col] == "o":
                chip_o_rect = chip_o_surf.get_rect(center=(col * SQUARE_SIZE + SQUARE_SIZE/2, row * SQUARE_SIZE + SQUARE_SIZE/2))
                screen.blit(chip_o_surf, chip_o_rect)


def draw_game_over():
    screen.fill(BG_COLOR)
    # display who wins
    if winner != 0:
        end_text = f"Player {winner} wins!"
    else:
        end_text = "No one wins!"
    # to print to screen: 1. surface, 2. rect, 3. blit
    end_surf = game_over_font.render(end_text, 0, LINE_COLOR)
    end_rect = end_surf.get_rect(center = (WIDTH//2, HEIGHT//2 - 50))  # slightly above the middle
    screen.blit(end_surf, end_rect)

    # to add a restart option
    restart_text = "Press r to play the game again ..."
    restart_surf = game_over_font.render(restart_text, 0, LINE_COLOR)
    restart_rect = restart_surf.get_rect(center = (WIDTH//2, HEIGHT//2 + 20))
    screen.blit(restart_surf, restart_rect)

screen.fill(BG_COLOR) # changes background color using constants RBG values
draw_grid() # draws 2 horizontal lines
draw_chip() # draws x in the middle box.


while True:
    #event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()   # ends the entire program when you close the screen. You don't get error when closing.
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:  # adding game over will not let you press more if someone won.
            x, y = event.pos    # returns row and column value of where the click occurs
            row = y//SQUARE_SIZE  # this returns the index value which can be used in the list in the backend
            col = x//SQUARE_SIZE  # now need to display the row and col on board.
            # print(x,y)
            # print(row,col)
            if available_square(board, row, col): # if position is available then
                mark_square(board, row, col, chip)
                if check_if_winner(board, chip):
                    game_over = True
                    winner = player
                else:
                    if board_is_full(board):
                        winner = 0
                        game_over = True
            player = 2 if player == 1 else 1
            chip = 'o' if chip == 'x' else 'x'
            draw_chip() # where you click puts an x or o alternatively

        # check if user is pressing r
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over == True:   # the specific r key only when the game is over so that it is not reset in the middle of the game.
                # restart the game
                screen.fill(BG_COLOR)
                draw_grid()
                player = 1
                chip = 'x'
                game_over = False
                winner = 0
                board = initialize_board()   # restart 2d list


     # get a blank screen to show the winner and a reset option.
    if game_over:
        pygame.display.update()
        pygame.time.delay(500)   # delay so that the final chip is shown before changing to white screen.
        draw_game_over()

    pygame.display.update()