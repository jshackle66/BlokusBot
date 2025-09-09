from flask import Flask
from flask_cors import CORS
import random
import sqlite3
from blokus.game import Game, game_from_string
from blokus.position import Position

app = Flask(__name__)
CORS(app, origins="*", methods=['GET', 'POST'], headers=['Content-Type'])

# Connect to SQLite
def get_db():
    conn = sqlite3.connect('game.db')
    conn.row_factory = sqlite3.Row
    return conn

# Initialize database 
def init_db():
    conn = get_db()
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS games
                 (game_id INTEGER PRIMARY KEY,
                  game_state TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Start game
@app.route('/start_game')
def start_game():
    game_id = random.randint(1000, 9999)
    game = Game()
    game_state = str(game)
    conn = get_db()
    c = conn.cursor()
    c.execute('INSERT INTO games (game_id, game_state) VALUES (?, ?)', 
             (game_id, game_state))
    conn.commit()
    conn.close()
    return str(game_id)

def get_game(game_id: int) -> Game | None:
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT game_state FROM games WHERE game_id = ?', (game_id, ))
    result = c.fetchone()
    conn.close()
    if result is None:
        return None
    return game_from_string(result['game_state'])

def update_game(game_id: int, game: Game):
    conn = get_db()
    c = conn.cursor()
    c.execute('UPDATE games SET game_state = ? WHERE game_id = ?', (str(game), game_id))
    conn.commit()
    conn.close()

# Get board
@app.route('/get_board/<int:game_id>')
def get_board(game_id: int):
    game = get_game(game_id)
    if game is None:
        raise Exception("Game not found")
    return str(game.board)

# Place block
@app.route('/place_block/<int:game_id>/<int:pos_x>/<int:pos_y>/<int:block_id>')
def place_block(game_id: int, pos_x: int, pos_y: int, block_id: int):
    game = get_game(game_id)
    if game is None:
        raise Exception("Game not found")
    print(game.board.pretty_string())
    game.place_block(block_id, Position(pos_x, pos_y))
    update_game(game_id, game)
    return str(game.board)

# Rotate block
@app.route('/rotate_block/<int:game_id>/<int:block_id>')
def rotate_block(game_id: int, block_id: int):
    game = get_game(game_id)
    if game is None:
        raise Exception("Game not found")
    game.rotate_block(block_id)
    update_game(game_id, game)
    return "Operation successful"

# Get available blocks
@app.route('/get_blocks/<int:game_id>/<int:player_id>')
def get_blocks(game_id: int, player_id: int):
    game = get_game(game_id)
    if game is None:
        raise Exception("Game not found")
    blocks = game.get_player_blocks(player_id)
    return str(list(map(str, blocks)))
    

# Is valid move
@app.route('/is_valid_move/<int:game_id>/<int:pos_x>/<int:pos_y>/<int:block_id>')
def is_valid_move(game_id: int, pos_x: int, pos_y: int, block_id: int):
    game = get_game(game_id)
    if game is None:
        raise Exception("Game not found")
    return str(game.is_valid_move(block_id, Position(pos_x, pos_y)))