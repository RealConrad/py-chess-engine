
class Move:
    def __init__(self, from_x, from_y, to_x, to_y):
        self.from_x = from_x
        self.from_y = from_y
        self.to_x = to_x
        self.to_y = to_y
        self.castling = False
        self.en_passant = False
        self.promotion = False
    
    def from_square(self):
        return (self.from_x, self.from_y)
    
    def to_square(self):
        return (self.to_x, self.to_y)
