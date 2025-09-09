import { Directions } from "./Directions";
import { State } from "./State";

const backendUrl = "http://localhost:5000/";

export async function startGame(): Promise<number> {
    return fetch(backendUrl + "start_game")
        .then(response => response.text())
        .then(text => parseInt(text));
}

function boardFromString(s: string): State[][] {
    const rows = s.split("|");
    const board: State[][] = [];
    for (let i = 0; i < rows.length; i++) {
        const row = rows[i];
        const rowArray: State[] = [];
        for (let j = 0; j < row.length; j++) {
            switch (row[j]) {
                case "0":
                    rowArray.push(State.MISSING);
                    break;
                case "1":
                    rowArray.push(State.P1);
                    break;
                case "2":
                    rowArray.push(State.P2);
                    break;
                case "3":
                    rowArray.push(State.P3);
                    break;
                case "4":
                    rowArray.push(State.P4);
                    break;
                default:
                    throw new Error("Invalid character in board string: " + row[j]);
            }
        }
        board.push(rowArray);
    }
    return board;
}

export async function getGameState(gameId: number): Promise<State[][]> {
    return fetch(backendUrl + "get_board/" + gameId)
        .then(response => response.text())
        .then(response => boardFromString(response));
}

export async function getPlayerBlocks(gameId: number, playerId: number): Promise<Directions[][]> {
    return fetch(backendUrl + "get_blocks/" + gameId + "/" + playerId)
        .then(response => response.text())
        .then(response => {
            const blockList = eval(response);
            const blocks: Directions[][] = [];
            for (const block of blockList) {
                const newBlock: Directions[] = [];
                for (const direction of eval(block)) {
                    console.log(direction);
                    switch (direction) {
                        case "UP":
                            newBlock.push(Directions.Up);
                            break;
                        case "RIGHT":
                            newBlock.push(Directions.Right);
                            break;
                        case "DOWN":
                            newBlock.push(Directions.Down);
                            break;
                        case "LEFT":
                            newBlock.push(Directions.Left);
                            break;
                        default:
                            throw new Error("Invalid character in block string: " + direction);
                    }
                }
                blocks.push(newBlock);
            }
            return blocks;
        });
}

export async function placeBlock(gameId: number, blockId: number, x: number, y: number): Promise<State[][]> {
    return fetch(backendUrl + "place_block/" + gameId + "/" + x + "/" + y + "/" + blockId)
        .then(response => response.text())
        .then(response => boardFromString(response));
}

export async function rotateBlock(gameId: number, blockId: number): Promise<void> {
    return fetch(backendUrl + "rotate_block/" + gameId + "/" + blockId)
        .then(response => response.text())
        .then(response => console.log(response));
}