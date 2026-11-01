"""Unit tests for Minimax AI algorithm (FR-06, NFR-01)."""

import time
import unittest
from src.core.board import Board
from src.core.game_state import Player, GameStatus
from src.core.rules import Rules
from src.core.ai.minimax import MinimaxAI


class TestMinimax(unittest.TestCase):
    """Test suite for Minimax decision making, blocking, winning, and optimality."""

    def setUp(self) -> None:
        self.ai = MinimaxAI(ai_player=Player.O, difficulty="hard")
        self.board = Board()

    def test_ai_takes_immediate_win(self) -> None:
        """AI must prioritize completing its own 3-in-a-row to win immediately."""
        # O O _
        # X X _
        # _ _ _
        self.board.make_move(0, 0, "O")
        self.board.make_move(0, 1, "O")
        self.board.make_move(1, 0, "X")
        self.board.make_move(1, 1, "X")

        best_move = self.ai.get_best_move(self.board)
        self.assertEqual(best_move, (0, 2))

    def test_ai_blocks_opponent_immediate_win(self) -> None:
        """AI must block the opponent when opponent has 2-in-a-row with an empty third cell."""
        # X X _
        # _ O _
        # _ _ _
        self.board.make_move(0, 0, "X")
        self.board.make_move(0, 1, "X")
        self.board.make_move(1, 1, "O")

        best_move = self.ai.get_best_move(self.board)
        self.assertEqual(best_move, (0, 2))

    def test_ai_never_loses(self) -> None:
        """AI playing as Player O against random / greedy moves must never lose (FR-06)."""
        # Test 10 simulated games with random human moves against Hard AI
        import random

        for seed in range(10):
            random.seed(seed)
            board = Board()
            current_player = Player.X  # Human starts

            while not Rules.is_game_over(board):
                if current_player == Player.X:
                    moves = board.get_available_moves()
                    row, col = random.choice(moves)
                    board.make_move(row, col, Player.X.value)
                    current_player = Player.O
                else:
                    move = self.ai.get_best_move(board)
                    self.assertIsNotNone(move)
                    board.make_move(move[0], move[1], Player.O.value)
                    current_player = Player.X

            status = Rules.evaluate_status(board)
            # AI (O) must either WIN or DRAW; Human (X) must NEVER win
            self.assertIn(
                status,
                [GameStatus.O_WON, GameStatus.DRAW],
                f"Hard AI lost on seed {seed}!\nFinal board:\n{board}",
            )

    def test_performance_first_move(self) -> None:
        """Minimax decision time must satisfy NFR-01 (< 100ms)."""
        start = time.perf_counter()
        move = self.ai.get_best_move(self.board)
        elapsed_ms = (time.perf_counter() - start) * 1000

        self.assertIsNotNone(move)
        self.assertLess(
            elapsed_ms,
            100.0,
            f"AI move took {elapsed_ms:.2f}ms which exceeds the 100ms threshold.",
        )

    def test_difficulties(self) -> None:
        """Easy and Medium AI modes return valid moves."""
        for diff in ["easy", "medium"]:
            ai = MinimaxAI(ai_player=Player.O, difficulty=diff)
            move = ai.get_best_move(self.board)
            self.assertIn(move, self.board.get_available_moves())


if __name__ == "__main__":
    unittest.main()
