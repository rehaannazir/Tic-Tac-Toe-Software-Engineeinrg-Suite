"""Game state representation and tracking."""

from dataclasses import dataclass
from enum import Enum
from typing import List, Optional, Tuple

from src.core.board import Board


class Player(str, Enum):
    """Player marks in Tic-Tac-Toe."""
    X = "X"
    O = "O"

    def opponent(self) -> "Player":
        """Return the other player."""
        return Player.O if self == Player.X else Player.X


class GameStatus(str, Enum):
    """Current state of a game."""
    IN_PROGRESS = "IN_PROGRESS"
    X_WON = "X_WON"
    O_WON = "O_WON"
    DRAW = "DRAW"


@dataclass(frozen=True)
class Move:
    """Record of a played move."""
    row: int
    col: int
    player: Player


class GameState:
    """Encapsulates the full state and history of a Tic-Tac-Toe session."""

    def __init__(self, starting_player: Player = Player.X) -> None:
        self.board = Board()
        self.starting_player = starting_player
        self.current_player: Player = starting_player
        self.status: GameStatus = GameStatus.IN_PROGRESS
        self.move_history: List[Move] = []
        self.winning_line: Optional[List[Tuple[int, int]]] = None

    def switch_player(self) -> None:
        """Switch current player to opponent."""
        self.current_player = self.current_player.opponent()

    def record_move(self, row: int, col: int, player: Player) -> None:
        """Push move into history."""
        self.move_history.append(Move(row=row, col=col, player=player))

    def pop_move(self) -> Optional[Move]:
        """Pop and return the most recent move from history."""
        if not self.move_history:
            return None
        return self.move_history.pop()

    def reset(self) -> None:
        """Reset game to initial empty state."""
        self.board.reset()
        self.current_player = self.starting_player
        self.status = GameStatus.IN_PROGRESS
        self.move_history.clear()
        self.winning_line = None
