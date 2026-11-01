"""Unit tests for Board domain model (FR-01, FR-02, FR-07)."""

import unittest
from src.core.board import Board


class TestBoard(unittest.TestCase):
    """Test suite for Board initialization, movements, and validations."""

    def setUp(self) -> None:
        self.board = Board()

    def test_initial_empty_board(self) -> None:
        """Board should initialize 3x3 empty cells (FR-01)."""
        available = self.board.get_available_moves()
        self.assertEqual(len(available), 9)
        self.assertFalse(self.board.is_full())
        for r in range(3):
            for c in range(3):
                self.assertTrue(self.board.is_empty(r, c))
                self.assertEqual(self.board.get_cell(r, c), Board.EMPTY_CELL)

    def test_valid_and_invalid_moves(self) -> None:
        """Move validation on empty, occupied, and out-of-bound cells (FR-02)."""
        # Valid move
        self.assertTrue(self.board.make_move(0, 0, "X"))
        self.assertEqual(self.board.get_cell(0, 0), "X")
        self.assertFalse(self.board.is_empty(0, 0))

        # Duplicate move on occupied cell
        self.assertFalse(self.board.make_move(0, 0, "O"))

        # Out-of-bounds moves
        self.assertFalse(self.board.make_move(-1, 0, "X"))
        self.assertFalse(self.board.make_move(3, 1, "X"))
        self.assertFalse(self.board.make_move(1, 3, "X"))

    def test_undo_move(self) -> None:
        """Undoing a move should reset cell to empty (FR-08)."""
        self.board.make_move(1, 1, "O")
        self.assertFalse(self.board.is_empty(1, 1))

        self.assertTrue(self.board.undo_move(1, 1))
        self.assertTrue(self.board.is_empty(1, 1))
        self.assertFalse(self.board.undo_move(-1, 0))

    def test_board_is_full(self) -> None:
        """Board correctly identifies when all 9 cells are occupied."""
        moves = [(r, c) for r in range(3) for c in range(3)]
        for r, c in moves:
            self.board.make_move(r, c, "X")
        self.assertTrue(self.board.is_full())
        self.assertEqual(len(self.board.get_available_moves()), 0)

    def test_board_reset(self) -> None:
        """Reset clears all placed marks on the board (FR-07)."""
        self.board.make_move(0, 0, "X")
        self.board.make_move(1, 1, "O")
        self.board.reset()
        self.assertEqual(len(self.board.get_available_moves()), 9)
        self.assertFalse(self.board.is_full())

    def test_clone(self) -> None:
        """Cloned board is independent of original board."""
        self.board.make_move(0, 0, "X")
        cloned = self.board.clone()
        cloned.make_move(0, 1, "O")

        self.assertEqual(cloned.get_cell(0, 1), "O")
        self.assertTrue(self.board.is_empty(0, 1))

    def test_str_representation(self) -> None:
        """String representation contains expected dividers."""
        output = str(self.board)
        self.assertIn("---+---+---", output)


if __name__ == "__main__":
    unittest.main()
