import { State } from "../State";
import "./Board.css";

interface BoardProps {
    rows: number,
    columns: number,
    gameState: State[][],
    placeBlock: (x: number, y: number) => void,
}

export function Board({rows, columns, gameState, placeBlock}: BoardProps) {
    const rowArray: JSX.Element[] = [];
    for (let i = 0; i < rows; i++) {
        const row: JSX.Element[] = [];
        for (let j = 0; j < columns; j++) {
            row.push(<div 
                className={gameState[i][j]}
                onClick={() => placeBlock(j, i)}>
                </div>);
        }
        rowArray.push(<div className="row">{row}</div>);
    }
    return (
        <div className="board">
            {rowArray}
        </div>
    );
}