"""Integration tests verifying full game lifecycle, state transitions, and UI flows."""

import io
import unittest
from unittest.mock import patch

from src.core.ai.minimax import MinimaxAI
from src.core.game_state import GameState, GameStatus, Player
from src.core.rules import Rules
from src.ui.app import run_cli_game


class TestGameFlow(unittest.TestCase):
    """Integration test suite covering end-to-end game flow and component interplay."""

    def setUp(self) -> None:
        self.game_state = GameState()

    def test_turn_alternation(self) -> None:
        """Verify turn switching after each move (FR-03)."""
        self.assertEqual(self.game_state.current_player, Player.X)
        self.game_state.board.make_move(0, 0, Player.X.value)
        self.game_state.record_move(0, 0, Player.X)
        self.game_state.switch_player()

        self.assertEqual(self.game_state.current_player, Player.O)
        self.game_state.board.make_move(1, 1, Player.O.value)
        self.game_state.record_move(1, 1, Player.O)
        self.game_state.switch_player()

        self.assertEqual(self.game_state.current_player, Player.X)

    def test_undo_move(self) -> None:
        """Verify popping moves restores board and maintains move history (FR-08)."""
        self.game_state.board.make_move(0, 0, Player.X.value)
        self.game_state.record_move(0, 0, Player.X)

        self.game_state.board.make_move(1, 1, Player.O.value)
        self.game_state.record_move(1, 1, Player.O)

        self.assertEqual(len(self.game_state.move_history), 2)

        # Pop move O
        last_move = self.game_state.pop_move()
        self.assertIsNotNone(last_move)
        if last_move:
            self.game_state.board.undo_move(last_move.row, last_move.col)
            self.assertEqual(last_move.player, Player.O)
        self.assertTrue(self.game_state.board.is_empty(1, 1))
        self.assertFalse(self.game_state.board.is_empty(0, 0))

    def test_complete_ai_match_flow(self) -> None:
        """Simulate a full game between Player X (scripted) and Minimax AI (Player O)."""
        ai = MinimaxAI(ai_player=Player.O, difficulty="hard")

        # Scripted player moves: (0,0), then (0,1), then (2,0)
        scripted_moves = [(0, 0), (0, 1), (2, 0)]
        script_idx = 0

        while self.game_state.status == GameStatus.IN_PROGRESS and not self.game_state.board.is_full():
            if self.game_state.current_player == Player.X:
                if script_idx < len(scripted_moves) and self.game_state.board.is_empty(*scripted_moves[script_idx]):
                    r, c = scripted_moves[script_idx]
                    script_idx += 1
                else:
                    available = self.game_state.board.get_available_moves()
                    if not available:
                        break
                    r, c = available[0]

                self.game_state.board.make_move(r, c, Player.X.value)
                self.game_state.record_move(r, c, Player.X)
            else:
                move = ai.get_best_move(self.game_state.board)
                self.assertIsNotNone(move)
                if move:
                    r, c = move
                    self.game_state.board.make_move(r, c, Player.O.value)
                    self.game_state.record_move(r, c, Player.O)

            status = Rules.evaluate_status(self.game_state.board)
            self.game_state.status = status
            if status == GameStatus.IN_PROGRESS:
                self.game_state.switch_player()

        # Terminal state must be valid
        self.assertIn(self.game_state.status, [GameStatus.X_WON, GameStatus.O_WON, GameStatus.DRAW])

    def test_full_headless_game_session(self) -> None:
        """Test CLI mode execution with mock user input sequence (FR-09)."""
        # Simulate quick win for X in PvP mode:
        # Move sequence: (0,0)[X], (1,0)[O], (0,1)[X], (1,1)[O], (0,2)[X] -> X wins row 0
        inputs = iter(["0 0", "1 0", "0 1", "1 1", "0 2"])

        with patch("builtins.input", lambda _: next(inputs)):
            with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                run_cli_game(mode="pvp")
                output = mock_stdout.getvalue()
                self.assertIn("Winner: Player X!", output)


if __name__ == "__main__":
    unittest.main()
