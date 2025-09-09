from enum import Enum

class State(Enum):
    MISSING = 0
    P1 = 1
    P2 = 2
    P3 = 3
    P4 = 4
    OUT_OF_BOUNDS = 5

state_to_visual = {
    State.MISSING: '⬜️',
    State.P1: '🟥',
    State.P2: '🟨',
    State.P3: '🟩',
    State.P4: '🟦',
    State.OUT_OF_BOUNDS: 'X'
}