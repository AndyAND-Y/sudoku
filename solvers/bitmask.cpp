#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <vector>

namespace py = pybind11;

// Core backtracking logic
bool backtrack(std::vector<std::vector<int>>& grid, 
               const std::vector<std::pair<int, int>>& empty_cells, 
               int idx, 
               int rows[9], int cols[9], int boxes[9]) {
    
    if (idx == empty_cells.size()) return true;

    int r = empty_cells[idx].first;
    int c = empty_cells[idx].second;
    int b = (r / 3) * 3 + (c / 3);

    // 0x3FE is binary 1111111110 (bits 1-9 set)
    int allowed = ~(rows[r] | cols[c] | boxes[b]) & 0x3FE;

    while (allowed) {
        int num_bit = allowed & -allowed; // Get Lowest Set Bit
        
        // Find bit position (equivalent to bit_length() - 1)
        int num = 0;
        int temp_bit = num_bit;
        while (temp_bit >>= 1) ++num;

        grid[r][c] = num;
        rows[r] |= num_bit;
        cols[c] |= num_bit;
        boxes[b] |= num_bit;

        if (backtrack(grid, empty_cells, idx + 1, rows, cols, boxes)) return true;

        // Backtrack
        rows[r] &= ~num_bit;
        cols[c] &= ~num_bit;
        boxes[b] &= ~num_bit;
        grid[r][c] = 0;
        allowed &= ~num_bit;
    }
    return false;
}

void solve_single(std::vector<std::vector<int>>& grid) {
    int rows[9] = {0}, cols[9] = {0}, boxes[9] = {0};
    std::vector<std::pair<int, int>> empty_cells;

    for (int r = 0; r < 9; ++r) {
        for (int c = 0; c < 9; ++c) {
            int val = grid[r][c];
            if (val == 0) {
                empty_cells.push_back({r, c});
            } else {
                int mask = 1 << val;
                rows[r] |= mask;
                cols[c] |= mask;
                boxes[(r / 3) * 3 + (c / 3)] |= mask;
            }
        }
    }
    backtrack(grid, empty_cells, 0, rows, cols, boxes);
}

// Bulk solver function for the Benchmark class
void solve_puzzles(std::vector<std::vector<std::vector<int>>>& puzzles) {
    for (auto& puzzle : puzzles) {
        solve_single(puzzle);
    }
}

// Pybind11 module definition
PYBIND11_MODULE(sudoku_cpp, m) {
    m.def("solve", &solve_puzzles, "Solve a list of Sudoku grids in C++");
}