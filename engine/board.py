WHITE = "white"
BLACK = "black"

PAWN = "p"
KNIGHT = "n"
BISHOP = "b"
ROOK = "r"
QUEEN = "q"
KING = "k"

class Piece:
    def __init__(self, type, colour):
        self.type = type
        self.colour = colour

class Board:
    def __init__(self):
        self.board = [
            [Piece(ROOK, BLACK), Piece(KNIGHT, BLACK), Piece(BISHOP, BLACK), Piece(QUEEN, BLACK), Piece(KING, BLACK), Piece(BISHOP, BLACK), Piece(KNIGHT, BLACK), Piece(ROOK, BLACK)],
            [Piece(PAWN, BLACK), Piece(PAWN, BLACK), Piece(PAWN, BLACK), Piece(PAWN, BLACK), Piece(PAWN, BLACK), Piece(PAWN, BLACK), Piece(PAWN, BLACK), Piece(PAWN, BLACK)],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [Piece(PAWN, WHITE), Piece(PAWN, WHITE), Piece(PAWN, WHITE), Piece(PAWN, WHITE), Piece(PAWN, WHITE), Piece(PAWN, WHITE), Piece(PAWN, WHITE), Piece(PAWN, WHITE)],
            [Piece(ROOK, WHITE), Piece(KNIGHT, WHITE), Piece(BISHOP, WHITE), Piece(QUEEN, WHITE), Piece(KING, WHITE), Piece(BISHOP, WHITE), Piece(KNIGHT, WHITE), Piece(ROOK, WHITE)],
        ]
    def __str__(self):
        return_str = ""
        for row in self.board:
            for piece in row:
                if piece is None:
                    return_str += ". "
                else:
                    return_str += piece.type + " "
            return_str += "\n"
        return return_str

    def is_square_empty(self, x, y):
        return self.board[y][x] is None
    
    def is_in_bounds(self, x, y):
        return x >= 0 and x < 8 and y >= 0 and y < 8

    def get_piece(self, x, y):
        return self.board[y][x]
    
    def apply_move(self, move):
        piece = self.get_piece(move.from_x, move.from_y)
        self.board[move.from_y][move.from_x] = None
        self.board[move.to_y][move.to_x] = piece