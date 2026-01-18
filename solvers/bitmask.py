from typing import List
from utils.constants import SudokuGrid
from utils.solver import SudokuSolver


def solve_single(grid: SudokuGrid) -> bool:
    rows = [0] * 9
    cols = [0] * 9
    boxes = [0] * 9

    def get_box(r, c): return (r // 3) * 3 + (c // 3)

    empty_cells = []
    for r in range(9):
        for c in range(9):
            val = grid[r][c]
            if val == 0:
                empty_cells.append((r, c))
            else:
                mask = 1 << val
                rows[r] |= mask
                cols[c] |= mask
                boxes[get_box(r, c)] |= mask

    def backtrack(idx: int) -> bool:
        if idx == len(empty_cells):
            return True

        r, c = empty_cells[idx]
        b = get_box(r, c)
        
        allowed = ~(rows[r] | cols[c] | boxes[b]) & 0x3FE
        
        while allowed:
            
            num_bit = allowed & -allowed 
            num = num_bit.bit_length() - 1 # Convert bit position back to 1-9
            
            grid[r][c] = num
            rows[r] |= num_bit
            cols[c] |= num_bit
            boxes[b] |= num_bit
            
            if backtrack(idx + 1):
                return True
            
            rows[r] &= ~num_bit
            cols[c] &= ~num_bit
            boxes[b] &= ~num_bit
            grid[r][c] = 0
            
            allowed &= ~num_bit
            
        return False

    return backtrack(0)


class BitmaskSudokuSolver(SudokuSolver):
    @staticmethod
    def solve(puzzles: List[SudokuGrid]) -> None:
        for p in puzzles:
            solve_single(p)
    @staticmethod
    def _solve_single(puzzle: SudokuGrid):
        solve_single(puzzle) 