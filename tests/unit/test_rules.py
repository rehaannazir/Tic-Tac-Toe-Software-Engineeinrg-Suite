"""Unit tests for Rules engine (FR-04, FR-05)."""

import unittest
from src.core.board import Board
from src.core.game_state import GameStatus, Player
from src.core.rules import Rules


class TestRules(unittest.TestCase):
    """Test suite for game rules, win detection, and draw conditions."""

    def setUp(self) -> None:
        self.board = Board()

    def test_initial_state_in_progress(self) -> None:
        """Empty board should evaluate to IN_PROGRESS."""
        self.assertEqual(Rules.evaluate_status(self.board), GameStatus.IN_PROGRESS)
        self.assertIsNone(Rules.check_winner(self.board))
        self.assertFalse(Rules.is_game_over(self.board))

    def test_row_col_diagonal_wins(self) -> None:
        """Verify wins across all rows, columns, and diagonals (FR-04)."""
        # Test Row 0 win for X
        self.board.make_move(0, 0, "X")
        self.board.make_move(0, 1, "X")
        self.board.make_move(0, 2, "X")
        self.assertEqual(Rules.check_winner(self.board), Player.X)
        self.assertEqual(Rules.evaluate_status(self.board), GameStatus.X_WON)
        self.assertEqual(Rules.get_winning_line(self.board), [(0, 0), (0, 1), (0, 2)])
        self.assertTrue(Rules.is_game_over(self.board))

        # Test Col 1 win for O
        self.board.reset()
        self.board.make_move(0, 1, "O")
        self.board.make_move(1, 1, "O")
        self.board.make_move(2, 1, "O")
        self.assertEqual(Rules.check_winner(self.board), Player.O)
        self.assertEqual(Rules.evaluate_status(self.board), GameStatus.O_WON)
        self.assertEqual(Rules.get_winning_line(self.board), [(0, 1), (1, 1), (2, 1)])

        # Test Main Diagonal win for X
        self.board.reset()
        self.board.make_move(0, 0, "X")
        self.board.make_move(1, 1, "X")
        self.board.make_move(2, 2, "X")
        self.assertEqual(Rules.check_winner(self.board), Player.X)
        self.assertEqual(Rules.get_winning_line(self.board), [(0, 0), (1, 1), (2, 2)])

        # Test Anti-Diagonal win for O
        self.board.reset()
        self.board.make_move(0, 2, "O")
        self.board.make_move(1, 1, "O")
        self.board.make_move(2, 0, "O")
        self.assertEqual(Rules.check_winner(self.board), Player.O)
        self.assertEqual(Rules.get_winning_line(self.board), [(0, 2), (1, 1), (2, 0)])

    def test_draw_condition(self) -> None:
        """Board filled without a winner must result in DRAW (FR-05)."""
        # X O X
        # X X O
        # O X O
        moves = [
            (0, 0, "X"), (0, 1, "O"), (0, 2, "X"),
            (1, 0, "X"), (1, 1, "X"), (1, 2, "O"),
            (2, 0, "O"), (2, 1, "X"), (2, 2, "O"),
        ]
        for r, c, p in moves:
            self.board.make_move(r, c, p)

        self.assertIsNone(Rules.check_winner(self.board))
        self.assertEqual(Rules.evaluate_status(self.board), GameStatus.DRAW)
        self.assertTrue(Rules.is_game_over(self.board))
        self.assertIsNone(Rules.get_winning_line(self.board))


if __name__ == "__main__":
    unittest.main()
