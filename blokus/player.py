from typing import Any, Generator, List
from blokus.board import Board, board_from_string
from blokus.block import Block, block_from_str, valid_blocks
from blokus.position import Position
from blokus.state import State
from blokus.move import Move

class Player:

    player_marker: State

    is_first_move = True
    starting_position: Position
    blocks: List[Block]

    def __init__(self, s: State, starting_position: Position):
        self.player_marker = s
        self.starting_position = starting_position
        self.blocks: List[Block] = valid_blocks.copy()

    def rotate_block(self, index: int):
        self.blocks[index].rotate_90()
    
    def place_block(self, index: int, position: Position, board: Board):
        block = self.blocks[index]
        print("Placing block ", block, " at ", position)
        if board.is_valid(block, position, self.player_marker, self.is_first_move, self.starting_position):
            board.place_block(block, position, self.player_marker)
            self.blocks.remove(block)
            if self.is_first_move:
                self.is_first_move = False
            return True
        return False
    
    def find_all_valid_moves(self, board: Board):
        valid_moves: List[Move] = []
        for (move, _) in self.find_all_valid_moves_and_boards(board):
            valid_moves.append(move)
        return valid_moves
    
    def find_all_valid_moves_and_boards(self, board: Board) -> Generator[tuple[Move, Board], Any, None]:
        for i in range(0, len(self.blocks)):
            for x in range(0, len(board.board)):
                for y in range(0, len(board.board)):
                    for rotations in range(0, 4):
                        self.blocks[i].rotate_90()
                        if board.is_valid(self.blocks[i], Position(x, y), self.player_marker, self.is_first_move, self.starting_position):
                            board_copy: Board = board_from_string(str(board))
                            board_copy.place_block(self.blocks[i], Position(x, y), self.player_marker)
                            yield (Move(i, rotations, Position(x, y)), board_copy)
    
    def is_valid_move(self, index: int, position: Position, board: Board):
        block = self.blocks[index]
        return board.is_valid(block, position, self.player_marker, self.is_first_move, self.starting_position)
    
    def get_score(self): 
        score = 0
        for block in self.blocks:
            score += block.size()
        return score
    
    def __str__(self):
        s = ""
        s += self.player_marker.name + "\n"
        s += str(self.is_first_move) + "\n"
        s += str(self.starting_position.x) + " " + str(self.starting_position.y) + "\n"
        for block in self.blocks:
            s += str(block) + "\n"
        return s

def player_from_string(s: str) -> Player:
    lines = s.split("\n")
    player = Player(State[lines[0]], Position(0, 0))
    player.is_first_move = lines[1].lower() == "true"
    x, y = map(int, lines[2].split())
    player.starting_position = Position(x, y)
    player.blocks = []
    for i in range(3, len(lines)):
        if lines[i]:  # Only process non-empty lines
            player.blocks.append(block_from_str(lines[i]))
    return player