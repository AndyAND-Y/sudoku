import copy
import sys
import time
from typing import Any, Dict, List

import pandas as pd
from utils.constants import SudokuGrid
from utils.pack import flat_to_grid, unpack_puzzle_bitmask
from utils.solver import SudokuSolver
from solvers import SOLVER_REGISTRY


class Benchmark:

    def __init__(self, filepath:str):
        print(f"Opening {filepath}...")
        with open(filepath, "rb") as f:
            raw_data: bytes = f.read()

        puzzles: List[SudokuGrid] = []
        offset: int = 0
        data_len: int = len(raw_data)

        print("Unpacking puzzles...")
        while offset < data_len:
            # Using your imported utility function
            flat, bytes_read = unpack_puzzle_bitmask(raw_data[offset:])
            puzzles.append(flat_to_grid(flat))
            offset += bytes_read

        print(f"Ready!")
        self.puzzles = puzzles
        self.solvers: Dict[str, SudokuSolver] = {}

    def add_solver(self, solver: SudokuSolver):
        if isinstance(solver, type):
            raise TypeError(f"Expected an instance of {solver.__name__}, but got the class itself.")
        self.solvers[solver.__class__.__name__] = solver

    def benchmark(self, num_runs: int = 5):
        results_data: List[Dict[str, Any]] = []

        print(f"Starting benchmark: {len(self.solvers)} solvers, {num_runs} runs each...")

        for name, solver in self.solvers.items():
            print(f"Testing {name}")
            
            for run_idx in range(num_runs):
                fresh_puzzles = copy.deepcopy(self.puzzles)
                start = time.perf_counter_ns()
                solver.solve(puzzles=fresh_puzzles)
                end = time.perf_counter_ns()
                duration_ns = end - start
                duration_ms = duration_ns / 1_000_000
                pps = len(self.puzzles) / (duration_ns / 1_000_000_000)
                
                results_data.append({
                    "Solver": name,
                    "Run": run_idx + 1,
                    "(ms) Time": duration_ms,
                    "Puzzles/sec": pps
                })

        df = pd.DataFrame(results_data)
        summary = df.groupby("Solver").agg({
            "(ms) Time": ["mean", "std", "min", "max"],
            "Puzzles/sec": ["mean", "std", "min", "max"]
        })

        summary.columns = [' '.join(col).strip() for col in summary.columns.values]   
        baseline_pps = summary["Puzzles/sec mean"].min()
        summary["Speedup (x)"] = summary["Puzzles/sec mean"] / baseline_pps
        summary = summary.sort_values(by="Puzzles/sec mean", ascending=False)
        print("\n--- Benchmark Summary ---")
        print(summary.round(3))


def main():
    
    filepath: str = sys.argv[1] if len(sys.argv) > 1 else "puzzles/puzzles_42_100.mask"
    b = Benchmark(filepath=filepath)
    
    for name_solver, solver in SOLVER_REGISTRY.items():
        b.add_solver(solver)

    b.benchmark()

if __name__ == "__main__":
    main()