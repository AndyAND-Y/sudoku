import random
import sys
import os
from typing import List, Dict
from utils.constants import SudokuGrid, CELLS, FlatBoard
import utils.pack

def get_canonical_board() -> SudokuGrid:
    """Creates a basic valid Sudoku grid using a shifting pattern."""
    grid: SudokuGrid = [[0]*9 for _ in range(9)]
    for r in range(9):
        for c in range(9):
            grid[r][c] = ((r * 3 + r // 3 + c) % 9) + 1
    return grid

def shuffle_board(board: SudokuGrid, local_random: random.Random) -> SudokuGrid:
    """Transform the board using seed-based randomness."""
    res: SudokuGrid = [row[:] for row in board]
    
    # 1. Shuffle Numbers (mapping 1-9 to random 1-9)
    nums: List[int] = list(range(1, 10))
    local_random.shuffle(nums)
    mapping: Dict[int, int] = {i+1: nums[i] for i in range(9)}
    for r in range(9):
        for c in range(9):
            res[r][c] = mapping[res[r][c]]

    # 2. Shuffle Row Bands
    for i in range(0, 9, 3):
        indices: List[int] = [i, i+1, i+2]
        local_random.shuffle(indices)
        # Re-assign rows based on shuffled indices
        r0, r1, r2 = res[indices[0]], res[indices[1]], res[indices[2]]
        res[i], res[i+1], res[i+2] = r0, r1, r2
    return res

def create_puzzle(board: SudokuGrid, holes: int, local_random: random.Random) -> FlatBoard:
    """Removes numbers to create the puzzle state in a flattened format."""
    flat: FlatBoard = [cell for row in board for cell in row]
    indices: List[int] = list(range(CELLS))
    local_random.shuffle(indices)
    for i in range(holes):
        flat[indices[i]] = 0
    return flat

def main() -> None:
    # Parse arguments: count and seed
    try:
        no_of_puzzles: int = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
        user_seed: int = int(sys.argv[2]) if len(sys.argv) > 2 else 42
    except ValueError:
        print("Usage: python generator.py [count] [seed]")
        sys.exit(1)

    output_dir: str = "puzzles"
    os.makedirs(output_dir, exist_ok=True)

    rng: random.Random = random.Random(user_seed)
    base_solved_board: SudokuGrid = shuffle_board(get_canonical_board(), rng)
    
    filename: str = f"puzzles_{user_seed}_{no_of_puzzles}.mask"
    filepath: str = os.path.join(output_dir, filename)

    print(f"Generating {no_of_puzzles} puzzles (Bitmask format) with seed {user_seed}.")

    with open(filepath, "wb") as f:
        for _ in range(no_of_puzzles):
            # Generate a unique variation for every entry
            variation: SudokuGrid = shuffle_board(base_solved_board, rng)
            holes: int = rng.randint(40, 55)
            puzzle_flat = create_puzzle(variation, holes, rng)
            f.write(utils.pack.pack_puzzle_bitmask(puzzle_flat))

    file_size: int = os.path.getsize(filepath)
    print(f"Success! File created at: {filepath} ({file_size / (1024*1024):.2f} MB)")
    print(f"Avg bytes/puzzle: {file_size / no_of_puzzles:.1f}")

if __name__ == '__main__':
    main()