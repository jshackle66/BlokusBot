from blokus.position import Position

class Move:
    block_index: int
    position: Position
    rotations: int

    def __init__(self, block_index: int, rotations: int, position: Position):
        self.block_index = block_index
        self.rotations = rotations
        self.position = position