from typing import List, Tuple, Final

SudokuGrid = List[List[int]]
FlatBoard = List[int]

CELLS: Final[int] = 81
MASK_SIZE: Final[int] = 11