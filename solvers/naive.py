from typing import List, Tuple
from utils.constants import FlatBoard, SudokuGrid
from utils.solver import SudokuSolver

def is_valid(grid: SudokuGrid, row: int, col: int, num: int) -> bool:
   
    for x in range(9):
        if grid[row][x] == num or grid[x][col] == num:
            return False

    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if grid[i + start_row][j + start_col] == num:
                return False
    return True

def solve_naive(grid: SudokuGrid) -> bool:
    
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(grid, row, col, num):
                        grid[row][col] = num
                        if solve_naive(grid):
                            return True
                        grid[row][col] = 0
                return False
    return True

class NaiveSudokuSolver(SudokuSolver):
    @staticmethod
    def solve(puzzles: List[FlatBoard]) -> Tuple[float, float]:
        for p in puzzles:
            solve_naive(p)
        