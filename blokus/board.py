from typing import List, Tuple
from blokus.state import State, state_to_visual
from blokus.block import Block
from blokus.position import Position
from blokus.direction import Direction

class Board:

    board: List[List[State]] = []

    diagonals: List[Tuple[Direction, Direction]] = [
            (Direction.UP, Direction.RIGHT),
            (Direction.RIGHT, Direction.DOWN),
            (Direction.DOWN, Direction.LEFT),
            (Direction.LEFT, Direction.UP)
    ]

    next_to: List[Direction] = [
        Direction.UP,
        Direction.RIGHT,
        Direction.DOWN,
        Direction.LEFT
    ]

    def __init__(self, length: int):
        self.board = []
        for _ in range(0, length):
            row: List[State] = []
            for _ in range(0, length):
                row.append(State.MISSING)
            self.board.append(row)

    def get_state(self, position: Position) -> State:
        if position.x < 0 or position.y < 0 or position.x >= len(self.board) or position.y >= len(self.board):
            return State.OUT_OF_BOUNDS
        return self.board[position.y][position.x]

    def place_block(self, block: Block, position: Position, player: State):
        # Deduplicate positions so as to keep check in change_block
        # to ensure we don't overwrite exisitng pieces
        positions_to_change: set[Tuple[int, int]] = set()
        positions_to_change.add((position.x, position.y))
        for d in block.directions:
            position = position + d
            positions_to_change.add((position.x, position.y))

        for pos in positions_to_change:
            self.change_block(Position(pos[0], pos[1]), player)

    def is_valid(self, block: Block, start: Position, player: State, is_starting_move: bool, starting_position: Position) -> bool:
        position = start
        is_diagonal_to_self = False
        is_touching_starting_position = False
        
        directions = [d for d in block.directions]
        # Add UP to directions and move position down
        # This is so that all validations are performed inside for loop
        directions.insert(0, Direction.UP)
        position = position + Direction.DOWN

        for direction in directions:
            position = position + direction

            # Check if position is empty square
            if self.get_state(position) != State.MISSING:
                return False
            
            # Check if one of pieces is diagonal to self
            if not is_diagonal_to_self and not is_starting_move:
                for d in self.diagonals:
                    diagonal_position = position + d[0] + d[1]
                    if self.get_state(diagonal_position) == player:
                        is_diagonal_to_self = True
                        break
            
            if is_starting_move:
                if position.x == starting_position.x and position.y == starting_position.y:
                    is_touching_starting_position = True
            
            # Check if piece is next to self
            for d in self.next_to:
                next_to_position = position + d
                if self.get_state(next_to_position) == player:
                    return False
            
        return is_diagonal_to_self if not is_starting_move else is_touching_starting_position

    def change_block(self, position: Position, player: State):
        if self.get_state(position) != State.MISSING:
            raise Exception("Cannot change block that is already placed")
        self.board[position.y][position.x] = player
    
    def __str__(self):
        s = ""
        for row in self.board:
            for state in row:
                s += str(state.value)
            s += "|"
        return s
    
    def pretty_string(self):
        s = ""
        for row in self.board:
            for state in row:
                s += state_to_visual[state]
            s += "\n"
        return s
    
def board_from_string(s: str) -> Board:
    new_board: List[List[State]] = []
    rows = s.split("|")
    length = -1
    for row in rows:
        new_row: List[State] = []
        for c in row:
            new_row.append(State(int(c)))
        if len(new_row) == 0:
            continue
        length = len(new_row)
        new_board.append(new_row)
    if length == -1:
        raise Exception("Invalid board string")
    board = Board(length)
    board.board = new_board
    return board