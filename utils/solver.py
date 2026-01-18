from abc import ABC, abstractmethod
from typing import List
from utils.constants import FlatBoard

class SudokuSolver(ABC):
    
    @staticmethod
    @abstractmethod
    def solve(puzzles: List[FlatBoard]) -> None:
        pass
    