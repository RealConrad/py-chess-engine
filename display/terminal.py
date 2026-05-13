import engine.move

class TerminalDisplay:

    def display_board(self, board):
        print(board)
    
    def ask_move(self):
        move_str = input("Enter your move (e.g. e2e4): ")
        from_x = ord(move_str[0]) - ord('a')
        from_y = 8 - int(move_str[1])
        to_x = ord(move_str[2]) - ord('a')
        to_y = 8 - int(move_str[3])
        return engine.move.Move(from_x, from_y, to_x, to_y)