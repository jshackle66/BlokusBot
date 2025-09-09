# Blokus Bot

After losing the game of [Blokus](https://en.wikipedia.org/wiki/Blokus) too many times to my family, I have determined the need for some additional assistance. This repository is a project to create a Blokus engine to help me win.

## Project Overview

The project consists of four main elements:

1.  **Blokus Simulator**: A Python library that encapsulates the rules and logic of the game.
2.  **Blokus Visualizer**: A web application to play Blokus and visualize game states.
3.  **Evaluator Model**: A model to evaluate the strength of a given board position.
4.  **Search Algorithm**: An algorithm (e.g., Alpha-Beta pruning or Monte Carlo Tree Search) that uses the evaluator to find the best move.

Currently, the Simulator and Visualizer are complete. The Evaluator Model and Search Algorithm are yet to be implemented.

## Blokus Simulator

The core game logic is implemented in Python in the `/blokus` directory. It is a self-contained module that can be used to run simulations or build other Blokus-related tools.

Key features:
*   **Game Engine**: Implements all the rules of Blokus, including move validation, piece placement, and rotations.
*   **State Management**: The game state can be serialized to and deserialized from a string, allowing for easy saving and loading of games.
*   **Object-Oriented**: Designed with classes for `Game`, `Board`, `Player`, and `Block` to represent game components.
*   **Move Generation**: Capable of generating all valid moves for the current player.

## Blokus Visualizer

The visualizer allows you to play a game of Blokus in your browser. It consists of a React frontend and a Flask backend.

### Backend

The backend is a Flask server (`blokus-server.py`) that provides a REST API for the frontend.

*   **API**: Exposes endpoints to start a new game, get the current board state, place a block, and rotate a block.
*   **Persistence**: Uses a SQLite database (`game.db`) to store and manage multiple ongoing games.
*   **Game Logic**: Interfaces with the Blokus Simulator to handle all game-related operations.

To run the backend server:
```bash
pip install flask flask_cors
python blokus-server.py
```

### Frontend

The frontend is a React application located in the `/blokus-app` directory.

*   **UI**: Provides an interactive board and displays the available pieces for the current player.
*   **State Sync**: Fetches the game state from the backend and updates the UI accordingly.
*   **Interactivity**: Allows players to select a piece, rotate it, and place it on the board.

To run the frontend application:
```bash
cd blokus-app
npm install
npm run dev
```

## Evaluator and Search

The next steps for this project are to build an evaluation function and a search algorithm to create a formidable Blokus bot.

*   **Evaluator Model**: This will likely be a neural network trained to predict the outcome of the game from a given board state.
*   **Search Algorithm**: A search algorithm like MCTS or Alpha-Beta pruning will use the evaluator to explore the game tree and select the optimal move.
