from typing import List, Tuple, Final

SudokuGrid = List[List[int]]
FlatBoard = List[int]

CELLS: Final[int] = 81
MASK_SIZE: Final[int] = 11

def pack_puzzle_bitmask(flat_board: FlatBoard) -> bytes:
    """
    Packs a puzzle using a bitmask for presence and 4-bit nibbles for clues.
    Format: [1 byte: clue_count] [11 bytes: mask] [N bytes: packed clues]
    """
    clues: List[int] = [val for val in flat_board if val != 0]
    clue_count: int = len(clues)
    
    mask_bytes: bytearray = bytearray(MASK_SIZE)
    for i, val in enumerate(flat_board):
        if val != 0:
            mask_bytes[i // 8] |= (1 << (7 - (i % 8)))

    clue_data: bytearray = bytearray()
    for i in range(0, clue_count, 2):
        high: int = clues[i] << 4
        low: int = clues[i+1] if (i+1) < clue_count else 0
        clue_data.append(high | low)

    return bytes([clue_count]) + bytes(mask_bytes) + bytes(clue_data)

def unpack_puzzle_bitmask(data_stream: bytes) -> Tuple[FlatBoard, int]:
    """
    Decodes one puzzle from a byte stream.
    Returns the flattened board and the total number of bytes read.
    """
    clue_count: int = data_stream[0]
    mask_bytes: bytes = data_stream[1 : 1 + MASK_SIZE]
    
    clue_bytes_len: int = (clue_count + 1) // 2
    clue_data: bytes = data_stream[1 + MASK_SIZE : 1 + MASK_SIZE + clue_bytes_len]
    
    extracted_clues: List[int] = []
    for b in clue_data:
        extracted_clues.append(b >> 4)
        if len(extracted_clues) < clue_count:
            extracted_clues.append(b & 0x0F)
            
    board: FlatBoard = [0] * CELLS
    clue_idx: int = 0
    for i in range(CELLS):
        if (mask_bytes[i // 8] >> (7 - (i % 8))) & 1:
            board[i] = extracted_clues[clue_idx]
            clue_idx += 1
            
    total_bytes_read: int = 1 + MASK_SIZE + clue_bytes_len
    return board, total_bytes_read

def flat_to_grid(flat: FlatBoard) -> SudokuGrid:
    """Reshapes the 1D list from the unpacker into a 2D grid for the solver."""
    return [flat[i:i+9] for i in range(0, CELLS, 9)]
