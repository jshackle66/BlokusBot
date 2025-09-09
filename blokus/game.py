from typing import List, Tuple, Generator, Any
from blokus.block import Block
from blokus.board import Board, board_from_string
from blokus.player import Player, player_from_string
from blokus.position import Position
from blokus.state import State
from blokus.move import Move
import json

class Game:

    board: Board
    players: Tuple[Player, Player, Player, Player]
    board_size = 20
    turn = 0

    def __init__(self):
        self.board = Board(self.board_size)
        self.players = (
            Player(State.P1, Position(0, 0)),
            Player(State.P2, Position(0, self.board_size - 1)),
            Player(State.P3, Position(self.board_size - 1, 0)), 
            Player(State.P4, Position(self.board_size - 1, self.board_size - 1))
        )

    def make_move(self, move: Move):
        player = self.players[self.turn]
        for _ in range(0, move.rotations + 1):
            player.rotate_block(move.block_index)
        self.place_block(move.block_index, move.position)

    def place_block(self, block_index: int, position: Position):
        player = self.players[self.turn]
        if player.place_block(block_index, position, self.board):
            self.turn = (self.turn + 1) % 4
        else:
            raise Exception("Cannot place block")

    def rotate_block(self, block_index: int):
        player = self.players[self.turn]
        player.rotate_block(block_index)
    
    def __str__(self) -> str:
        return json.dumps({
            "board": str(self.board),
            "players": [str(player) for player in self.players],
            "turn": self.turn
        })
    
    def get_all_valid_moves(self):
        player = self.players[self.turn]
        return player.find_all_valid_moves(self.board)

    def get_all_valid_boards(self) -> Generator[Board, Any, None]:
        player = self.players[self.turn]
        valid_moves = player.find_all_valid_moves(self.board)
        for move in valid_moves:
            board = Board(self.board_size)
            board.board = [row[:] for row in self.board.board]
            for _ in range(0, move.rotations + 1):
                player.rotate_block(move.block_index)
            board.place_block(player.blocks[move.block_index], move.position, player.player_marker)
            for _ in range(0, 4 - move.rotations - 1):
                player.rotate_block(move.block_index)
            yield board

    def is_end_state(self):
        for player in self.players:
            if len(player.find_all_valid_moves(self.board)) != 0:
                return False
        return True
    
    def skip_player(self):
        self.turn = (self.turn + 1) % 4

    def get_player_blocks(self, player_index: int) -> List[Block]:
        player = self.players[player_index]
        return player.blocks
    
    def is_valid_move(self, block_index: int, position: Position):
        player = self.players[self.turn]
        return player.is_valid_move(block_index, position, self.board)
    
    def get_scores(self) -> Tuple[int, int, int, int]:
        scores = [player.get_score() for player in self.players]
        best_score = min(scores)
        worst_score = max(scores)
        best_indices = [i for i, val in enumerate(scores) if val == best_score]
        worst_indices = [i for i, val in enumerate(scores) if val == worst_score]
        scores = [0, 0, 0, 0]
        for i in best_indices:
            scores[i] = 1
        for i in worst_indices:
            scores[i] = -1
        return tuple(scores) #type: ignore


def game_from_string(s: str) -> Game:
    data = json.loads(s)
    game = Game()
    game.board = board_from_string(data["board"])
    assert len(data["players"]) == 4
    game.players = tuple(player_from_string(player) for player in data["players"]) # type: ignore
    print(game.players[1].starting_position.x, game.players[1].starting_position.y)
    game.turn = data["turn"]
    return game