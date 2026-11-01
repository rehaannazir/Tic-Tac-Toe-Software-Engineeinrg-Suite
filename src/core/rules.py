"""Game rules and condition evaluation for Tic-Tac-Toe."""

from typing import List, Optional, Tuple

from src.core.board import Board
from src.core.game_state import GameStatus, Player


class Rules:
    """Evaluates win conditions, draw states, and legal transitions."""

    # All 8 possible winning lines in a 3x3 grid: 3 rows, 3 cols, 2 diagonals
    WINNING_COMBINATIONS: List[List[Tuple[int, int]]] = [
        # Rows
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        # Columns
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        # Diagonals
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)],
    ]

    @classmethod
    def get_winning_line(cls, board: Board) -> Optional[List[Tuple[int, int]]]:
        """Return the coordinates of the winning 3-in-a-row line, or None if no winner."""
        grid = board.grid
        for line in cls.WINNING_COMBINATIONS:
            (r1, c1), (r2, c2), (r3, c3) = line
            cell1 = grid[r1][c1]
            if cell1 != Board.EMPTY_CELL and cell1 == grid[r2][c2] == grid[r3][c3]:
                return line
        return None

    @classmethod
    def check_winner(cls, board: Board) -> Optional[Player]:
        """Return the winning Player (Player.X or Player.O), or None if no winner."""
        winning_line = cls.get_winning_line(board)
        if winning_line:
            r, c = winning_line[0]
            mark = board.get_cell(r, c)
            return Player(mark)
        return None

    @classmethod
    def evaluate_status(cls, board: Board) -> GameStatus:
        """Evaluate current board state and return corresponding GameStatus."""
        winner = cls.check_winner(board)
        if winner == Player.X:
            return GameStatus.X_WON
        elif winner == Player.O:
            return GameStatus.O_WON

        if board.is_full():
            return GameStatus.DRAW

        return GameStatus.IN_PROGRESS

    @classmethod
    def is_game_over(cls, board: Board) -> bool:
        """Return True if the game has ended (win or draw), False otherwise."""
        return cls.evaluate_status(board) != GameStatus.IN_PROGRESS
