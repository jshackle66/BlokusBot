from blokus.direction import Direction

class Position:
    x: int
    y: int

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __add__(self, other: Direction):
        if other == Direction.UP:
            return Position(self.x, self.y - 1)
        elif other == Direction.RIGHT:
            return Position(self.x + 1, self.y)
        elif other == Direction.DOWN:
            return Position(self.x, self.y + 1)
        elif other == Direction.LEFT:
            return Position(self.x - 1, self.y)
        
    def __str__(self):
        return f"({self.x}, {self.y})"

def rotate_90_direction(d: Direction) -> Direction:
    if d == Direction.UP:
        return Direction.RIGHT
    elif d == Direction.RIGHT:
        return Direction.DOWN
    elif d == Direction.DOWN:
        return Direction.LEFT
    elif d == Direction.LEFT:
        return Direction.UP