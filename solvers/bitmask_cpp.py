from . import sudoku_cpp
from typing import List
from utils.constants import SudokuGrid
from utils.solver import SudokuSolver


class CppBitmaskSolver(SudokuSolver):
    @staticmethod
    def solve(puzzles: List[SudokuGrid]) -> None:
        sudoku_cpp.solve(puzzles)