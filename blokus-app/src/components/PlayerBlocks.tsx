import { Directions } from "../Directions";
import { State } from "../State";
import "./Board.css";
import "./PlayerBlocks.css";

interface PlayerBlocksProps {
    blocks: Directions[][],
    state: State
    selectedBlock: number;
    setSelectedBlock: (block: number) => void;
}

export function PlayerBlocks({blocks, state, selectedBlock, setSelectedBlock}: PlayerBlocksProps) {
    const columns = 5; // Max block width 
    const perBlockRowLength = 6;
    const rows = perBlockRowLength * blocks.length;
    // Store each block in a 6x5 array
    
    const grid = Array(rows).fill(null).map(() => Array(columns).fill(false));

    blocks.forEach((block, blockIndex) => {
        const [netX, netY] = netChange(block);
        let x = Math.floor(2.5 - netX/2); // Start in middle column
        let y = blockIndex * perBlockRowLength + Math.floor(2.5 - netY/2); // Start in middle row of each 5x5 block
        
        grid[y][x] = blockIndex; // Mark starting position
        
        for (const direction of block) {
            if (direction === Directions.Left && x > 0) {
                x--;
            } else if (direction === Directions.Right && x < columns - 1) {
                x++;
            } else if (direction === Directions.Up && y > blockIndex * perBlockRowLength) {
                y--;
            } else if (direction === Directions.Down && y < (blockIndex + 1) * perBlockRowLength - 1) {
                y++;
            }
            grid[y][x] = blockIndex;
        }
    });

    return (
        <div className="blockView">
            {grid.flat().map((cell, i) => {
                const classNames: string[] = ["cellBlock"];

                if (typeof(cell) === "number") {
                    classNames.push(state);
                } else {
                    classNames.push(State.MISSING);
                }

                if (cell === selectedBlock) {
                    classNames.push("selected");
                }

                return <div key={i} className={classNames.join(" ")} onClick={() => {
                    setSelectedBlock(cell);
                }
                }/>
            })}
        </div>
    );
}

function netChange(block: Directions[]): [number, number] {
    let netX = 0;
    let netY = 0;
    for (const direction of block) {
        if (direction === Directions.Left) {
            netX--;
        } else if (direction === Directions.Right) {
            netX++;
        } else if (direction === Directions.Up) {
            netY--;
        } else if (direction === Directions.Down) {
            netY++;
        }
    }
    return [netX, netY];
}
