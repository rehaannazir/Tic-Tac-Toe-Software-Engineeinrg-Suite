"""Minimax algorithm implementation with optimal decision making."""

import math
import random
from typing import Optional, Tuple

from src.core.board import Board
from src.core.game_state import Player
from src.core.rules import Rules


class MinimaxAI:
    """Unbeatable AI player using the Minimax search algorithm."""

    def __init__(self, ai_player: Player = Player.O, difficulty: str = "hard") -> None:
        """Initialize the AI player with a marker (X or O) and difficulty level.

        Difficulty can be:
        - 'hard': Perfect unbeatable minimax play.
        - 'medium': 60% optimal move, 40% random move.
        - 'easy': Random legal moves.
        """
        self.ai_player = ai_player
        self.human_player = ai_player.opponent()
        self.difficulty = difficulty.lower()

    def get_best_move(self, board: Board) -> Optional[Tuple[int, int]]:
        """Return the optimal (row, col) move for the AI given the current board."""
        available_moves = board.get_available_moves()
        if not available_moves:
            return None

        # Easy difficulty: purely random
        if self.difficulty == "easy":
            return random.choice(available_moves)

        # Medium difficulty: sometimes random, sometimes optimal
        if self.difficulty == "medium" and random.random() < 0.4:
            return random.choice(available_moves)

        # If it's the very first move on an empty board, pick center or random corner for speed
        if len(available_moves) == 9:
            return (1, 1)

        best_score = -math.inf
        best_move: Optional[Tuple[int, int]] = None

        for row, col in available_moves:
            board.make_move(row, col, self.ai_player.value)
            score = self._minimax(board, depth=0, is_maximizing=False, alpha=-math.inf, beta=math.inf)
            board.undo_move(row, col)

            if score > best_score:
                best_score = score
                best_move = (row, col)

        return best_move

    def _minimax(
        self,
        board: Board,
        depth: int,
        is_maximizing: bool,
        alpha: float,
        beta: float,
    ) -> int:
        """Recursive minimax algorithm with alpha-beta pruning and depth penalty."""
        winner = Rules.check_winner(board)
        if winner == self.ai_player:
            return 10 - depth
        elif winner == self.human_player:
            return depth - 10
        elif board.is_full():
            return 0

        if is_maximizing:
            max_eval = -math.inf
            for row, col in board.get_available_moves():
                board.make_move(row, col, self.ai_player.value)
                eval_score = self._minimax(board, depth + 1, False, alpha, beta)
                board.undo_move(row, col)
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
            return int(max_eval)
        else:
            min_eval = math.inf
            for row, col in board.get_available_moves():
                board.make_move(row, col, self.human_player.value)
                eval_score = self._minimax(board, depth + 1, True, alpha, beta)
                board.undo_move(row, col)
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            return int(min_eval)
