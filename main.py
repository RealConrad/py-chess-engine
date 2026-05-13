import display.terminal
import engine.board

def main():

    display = display.terminal.TerminalDisplay()
    board = engine.board.Board()

    while True:
        display.display_board(board)
        move = display.ask_move()


if __name__=="__main__":
    main()
