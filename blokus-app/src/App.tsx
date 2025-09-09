import { useEffect, useState } from 'react'
import './App.css'
import { State } from './State'
import { Board } from './components/Board'
import { getGameState, getPlayerBlocks, placeBlock, rotateBlock, startGame } from './apiFunctions';
import { Directions } from './Directions';
import { PlayerBlocks } from './components/PlayerBlocks';

const rows = 20;
const columns = 20;
function App() {
  const [board, setBoard] = useState<State[][]>([]);
  const [player, setPlayer] = useState(0);
  const [playerBlocks, setPlayerBlocks] = useState<Directions[][]>([]);
  const [gameId, setGameId] = useState(-1);
  const [selectedBlock, setSelectedBlock] = useState(-1);


  useEffect(() => {
    getPlayerBlocks(gameId, player).then((blocks) => {
      setPlayerBlocks(blocks);
    });

    getGameState(gameId).then((board) => {
        setBoard(board);
    })
  }, [player, gameId]);

  useEffect(() => {
    startGame().then((gameId) => {
      setGameId(gameId);
      setPlayer(0);
    })
  }, []);

  function placeBlockInternal(x: number, y: number) {
    placeBlock(gameId, selectedBlock, x, y).then((board) => {
      setBoard(board);
      setPlayer((player + 1) % 4);
      setSelectedBlock(-1);
    });
  }

  return (
    <div className='gameView'>
    <div className='boardButtonView'>
      {board.length !== 0 && <Board rows={rows} columns={columns} gameState={board} placeBlock={placeBlockInternal}/>}
      <div className='buttonView'>
        <button onClick={async () => {
            await rotateBlock(gameId, selectedBlock);
            getPlayerBlocks(gameId, player).then((blocks) => {
                setPlayerBlocks(blocks);
            });
        }}>Rotate Block</button>
        </div>
      </div>
      <PlayerBlocks blocks={playerBlocks} state={Object.values(State)[player + 1]} selectedBlock={selectedBlock} setSelectedBlock={setSelectedBlock} />
    </div>
  )
}

export default App
