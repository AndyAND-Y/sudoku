from concurrent.futures import ProcessPoolExecutor
import os
from typing import List
from solvers.bitmask import BitmaskSudokuSolver
from utils.constants import SudokuGrid
from utils.solver import SudokuSolver


class MultiprocessingBitmaskSolver(SudokuSolver):
    @staticmethod
    def solve(puzzles: List[SudokuGrid]) -> None:
        with ProcessPoolExecutor(max_workers=os.cpu_count()) as executor:
            list(executor.map(BitmaskSudokuSolver._solve_single, puzzles))