from .naive import NaiveSudokuSolver
from .bitmask import BitmaskSudokuSolver
from .parallel_threads import ThreadedBitmaskSolver
from .parallel_process import MultiprocessingBitmaskSolver
from .bitmask_cpp import CppBitmaskSolver
# A simple dictionary to manage your "versions"
SOLVER_REGISTRY = {
    # "naive": NaiveSudokuSolver(),
    "bitmask": BitmaskSudokuSolver(),
    "threaded": ThreadedBitmaskSolver(),
    "processes": MultiprocessingBitmaskSolver(),
    "bitmask_cpp": CppBitmaskSolver()
}