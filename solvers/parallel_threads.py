from typing import List
from concurrent.futures import ThreadPoolExecutor
from utils.constants import SudokuGrid
from utils.solver import SudokuSolver
from solvers.bitmask import BitmaskSudokuSolver

class ThreadedBitmaskSolver(SudokuSolver):
    @staticmethod
    def solve(puzzles: List[SudokuGrid]) -> None:
        with ThreadPoolExecutor() as executor:
            executor.map(BitmaskSudokuSolver._solve_single, puzzles)