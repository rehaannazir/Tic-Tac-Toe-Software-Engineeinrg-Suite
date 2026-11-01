"""Board representation and grid operations for Tic-Tac-Toe."""

from typing import List, Optional, Tuple


class Board:
    """Represents a 3x3 Tic-Tac-Toe game board."""

    SIZE = 3
    EMPTY_CELL = " "

    def __init__(self, grid: Optional[List[List[str]]] = None) -> None:
        """Initialize the board. If grid is provided, copy it; otherwise create empty 3x3."""
        if grid:
            self._grid = [row[:] for row in grid]
        else:
            self._grid = [[self.EMPTY_CELL for _ in range(self.SIZE)] for _ in range(self.SIZE)]

    @property
    def grid(self) -> List[List[str]]:
        """Return a defensive copy of the grid."""
        return [row[:] for row in self._grid]

    def is_valid_position(self, row: int, col: int) -> bool:
        """Check if (row, col) coordinates are within 3x3 boundaries."""
        return 0 <= row < self.SIZE and 0 <= col < self.SIZE

    def is_empty(self, row: int, col: int) -> bool:
        """Check if the cell at (row, col) is empty."""
        if not self.is_valid_position(row, col):
            return False
        return self._grid[row][col] == self.EMPTY_CELL

    def get_cell(self, row: int, col: int) -> str:
        """Get the mark at (row, col)."""
        if not self.is_valid_position(row, col):
            raise IndexError(f"Position ({row}, {col}) out of bounds.")
        return self._grid[row][col]

    def make_move(self, row: int, col: int, mark: str) -> bool:
        """Place player mark at (row, col). Return True if successful, False otherwise."""
        if not self.is_valid_position(row, col):
            return False
        if not self.is_empty(row, col):
            return False
        self._grid[row][col] = mark
        return True

    def undo_move(self, row: int, col: int) -> bool:
        """Clear the cell at (row, col)."""
        if not self.is_valid_position(row, col):
            return False
        self._grid[row][col] = self.EMPTY_CELL
        return True

    def get_available_moves(self) -> List[Tuple[int, int]]:
        """Return list of (row, col) tuples for all empty cells."""
        moves: List[Tuple[int, int]] = []
        for r in range(self.SIZE):
            for c in range(self.SIZE):
                if self._grid[r][c] == self.EMPTY_CELL:
                    moves.append((r, c))
        return moves

    def is_full(self) -> bool:
        """Check if the board has no empty cells remaining."""
        return len(self.get_available_moves()) == 0

    def reset(self) -> None:
        """Reset all cells to empty."""
        self._grid = [[self.EMPTY_CELL for _ in range(self.SIZE)] for _ in range(self.SIZE)]

    def clone(self) -> "Board":
        """Return a deep copy of the board."""
        return Board(self._grid)

    def __str__(self) -> str:
        """String representation of the board."""
        lines = []
        for i, row in enumerate(self._grid):
            lines.append(" " + " | ".join(row) + " ")
            if i < self.SIZE - 1:
                lines.append("---+---+---")
        return "\n".join(lines)
