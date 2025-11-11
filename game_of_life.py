from typing import List
import random


class Creature:
    def __init__(self, is_alive: bool):
        self.is_alive = is_alive
        self.neighbors: List['Creature'] = []

    def add_neighbors(self, neighbors: List['Creature']) -> None:
        self.neighbors.extend(neighbors)

    def next_state(self) -> bool:
        alive_neighbors = sum(1 for neighbor in self.neighbors if neighbor.is_alive)
        if self.is_alive:
            return alive_neighbors in (2, 3)
        else:
            return alive_neighbors == 3


class Board:
    def __init__(self, size: int):
        self.size = size
        self.grid: List[List[Creature]] = [
            [Creature(random.choice((True, False))) for _ in range(size)] for _ in range(size)
        ]
        self.initialize_neighbors()
        self.next_grid: List[List[bool]] = [[False] * size for _ in range(size)]
        self.get_next_state()  # Initialize the next state grid

    def initialize_neighbors(self) -> None:
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        for i in range(self.size):
            for j in range(self.size):
                neighbors = []
                for di, dj in directions:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < self.size and 0 <= nj < self.size:
                        neighbors.append(self.grid[ni][nj])
                self.grid[i][j].add_neighbors(neighbors)

    def get_next_state(self) -> None:
        for i in range(self.size):
            for j in range(self.size):
                self.next_grid[i][j] = self.grid[i][j].next_state()

    def print_board(self) -> None:
        for row in self.grid:
            print(''.join('X' if creature.is_alive else ' ' for creature in row))
        print()

    def do_turn(self) -> None:
        for i in range(self.size):
            for j in range(self.size):
                self.grid[i][j].is_alive = self.next_grid[i][j]
        self.get_next_state()
        self.print_board()


def main() -> None:
    board_size = 10
    board = Board(board_size)
    board.print_board()

    turns = 5
    for _ in range(turns):
        board.do_turn()


if __name__ == "__main__":
    main()
