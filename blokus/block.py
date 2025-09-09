from blokus.direction import Direction
from blokus.position import rotate_90_direction
from typing import List

class MockBoard:
    def __init__(self, board_size: int):
        self.board_size = board_size
        self.board = [[False for _ in range(board_size)] for _ in range(board_size)]

    def place_block(self, x: int, y: int):
        self.board[x][y] = True

    def get_number_of_blocks(self):
        return sum(row.count(True) for row in self.board)

class Block:
    directions: List[Direction]

    def __init__(self, directions: List[Direction]):
        self.directions = directions

    def rotate_90(self):
        self.directions = [rotate_90_direction(d) for d in self.directions]

    def __str__(self) -> str:
        return str([d.name for d in self.directions])
    
    def size(self) -> int:
        mock_board = MockBoard(20)
        x, y = 10, 10
        mock_board.place_block(x, y)
        for d in self.directions:
            if d == Direction.UP:
                y -= 1
            elif d == Direction.RIGHT:
                x += 1
            elif d == Direction.DOWN:
                y += 1
            elif d == Direction.LEFT:
                x -= 1
            mock_board.place_block(x, y)
        return mock_board.get_number_of_blocks()
    
def block_from_str(s: str) -> Block:
    directions: List[Direction] = []
    for c in eval(s):
        if c == "UP":
            directions.append(Direction.UP)
        elif c == "RIGHT":
            directions.append(Direction.RIGHT)
        elif c == "DOWN":
            directions.append(Direction.DOWN)
        elif c == "LEFT":
            directions.append(Direction.LEFT)
    return Block(directions)

valid_blocks: List[Block] = [
    Block([Direction.UP, Direction.RIGHT]),
    Block([Direction.UP, Direction.RIGHT, Direction.DOWN]),
    Block([]),
    Block([Direction.UP]),
    Block([Direction.UP, Direction.UP]),
    Block([Direction.UP, Direction.UP, Direction.UP]),
    Block([Direction.UP, Direction.UP, Direction.UP, Direction.UP]),
    Block([Direction.UP, Direction.UP, Direction.RIGHT, Direction.RIGHT]),
    Block([Direction.DOWN, Direction.RIGHT, Direction.DOWN]),
    Block([Direction.UP, Direction.RIGHT, Direction.LEFT, Direction.UP]),
    Block([Direction.UP, Direction.LEFT, Direction.DOWN, Direction.LEFT]),
    Block([Direction.UP, Direction.RIGHT, Direction.LEFT, Direction.UP, Direction.UP]),
    Block([Direction.RIGHT, Direction.DOWN, Direction.RIGHT, Direction.DOWN]),
    Block([Direction.RIGHT, Direction.DOWN, Direction.DOWN, Direction.LEFT]),
    Block([Direction.RIGHT, Direction.DOWN, Direction.UP, Direction.RIGHT, Direction.UP]),
    Block([Direction.UP, Direction.RIGHT, Direction.UP, Direction.UP]),
    Block([Direction.UP, Direction.RIGHT, Direction.RIGHT, Direction.UP]),
    Block([Direction.UP, Direction.RIGHT, Direction.LEFT, Direction.LEFT, Direction.RIGHT, Direction.UP]),
    Block([Direction.UP, Direction.UP, Direction.DOWN, Direction.RIGHT, Direction.RIGHT]),
    Block([Direction.LEFT, Direction.UP, Direction.UP]),
    Block([Direction.LEFT, Direction.UP, Direction.UP, Direction.UP])
]