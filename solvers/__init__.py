from .naive import NaiveSudokuSolver
from .bitmask import BitmaskSudokuSolver
from .parallel_threads import ThreadedBitmaskSolver
from .parallel_process import MultiprocessingSudokuSolver
# A simple dictionary to manage your "versions"
SOLVER_REGISTRY = {
    # "naive": NaiveSudokuSolver(),
    "bitmask": BitmaskSudokuSolver(),
    "threaded": ThreadedBitmaskSolver(),
    "processes": MultiprocessingSudokuSolver()
}