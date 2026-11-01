"""User Interface for Tic-Tac-Toe supporting GUI (Tkinter) and CLI modes."""

import argparse
import sys
import tkinter as tk
from tkinter import messagebox
from typing import Optional

from src.core.ai.minimax import MinimaxAI
from src.core.game_state import GameState, GameStatus, Player
from src.core.rules import Rules


class TicTacToeApp:
    """Modern Tkinter graphical user interface for Tic-Tac-Toe."""

    def __init__(self, root: Optional[tk.Tk] = None) -> None:
        self.root = root or tk.Tk()
        self.root.title("Tic-Tac-Toe Engineering Suite")
        self.root.geometry("460x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.game_state = GameState()
        self.vs_ai = tk.BooleanVar(value=True)
        self.ai_difficulty = tk.StringVar(value="hard")
        self.ai = MinimaxAI(ai_player=Player.O, difficulty=self.ai_difficulty.get())

        self.x_score = 0
        self.o_score = 0
        self.draw_score = 0

        self.buttons: list[list[tk.Button]] = []
        self._build_ui()
        self._update_status_label()

    def _build_ui(self) -> None:
        """Construct the UI layout and widgets."""
        # Top Header Frame
        header_frame = tk.Frame(self.root, bg="#1e1e2e")
        header_frame.pack(fill=tk.X, pady=(15, 5))

        title_label = tk.Label(
            header_frame,
            text="Tic-Tac-Toe Suite",
            font=("Segoe UI", 20, "bold"),
            fg="#cdd6f4",
            bg="#1e1e2e",
        )
        title_label.pack()

        # Score Board Frame
        score_frame = tk.Frame(self.root, bg="#181825", bd=1, relief=tk.FLAT)
        score_frame.pack(fill=tk.X, padx=25, pady=8)

        self.score_label = tk.Label(
            score_frame,
            text="Player X: 0  |  Player O (AI): 0  |  Ties: 0",
            font=("Segoe UI", 10, "bold"),
            fg="#bac2de",
            bg="#181825",
            pady=6,
        )
        self.score_label.pack()

        # Controls & Modes Frame
        ctrl_frame = tk.Frame(self.root, bg="#1e1e2e")
        ctrl_frame.pack(fill=tk.X, padx=25, pady=4)

        mode_cb = tk.Checkbutton(
            ctrl_frame,
            text="Play vs AI",
            variable=self.vs_ai,
            command=self._on_mode_change,
            font=("Segoe UI", 10),
            fg="#cdd6f4",
            bg="#1e1e2e",
            selectcolor="#313244",
            activebackground="#1e1e2e",
            activeforeground="#cdd6f4",
        )
        mode_cb.pack(side=tk.LEFT)

        diff_menu = tk.OptionMenu(
            ctrl_frame,
            self.ai_difficulty,
            "easy",
            "medium",
            "hard",
            command=self._on_diff_change,
        )
        diff_menu.config(bg="#313244", fg="#cdd6f4", activebackground="#45475a", font=("Segoe UI", 9))
        diff_menu["menu"].config(bg="#313244", fg="#cdd6f4")
        diff_menu.pack(side=tk.RIGHT)

        diff_lbl = tk.Label(ctrl_frame, text="Difficulty: ", fg="#a6adc8", bg="#1e1e2e", font=("Segoe UI", 9))
        diff_lbl.pack(side=tk.RIGHT)

        # Status Label
        self.status_label = tk.Label(
            self.root,
            text="Turn: Player X",
            font=("Segoe UI", 13, "bold"),
            fg="#89b4fa",
            bg="#1e1e2e",
            pady=6,
        )
        self.status_label.pack()

        # 3x3 Grid Frame
        grid_frame = tk.Frame(self.root, bg="#313244", padx=4, pady=4)
        grid_frame.pack(pady=10)

        for r in range(3):
            row_buttons: list[tk.Button] = []
            for c in range(3):
                btn = tk.Button(
                    grid_frame,
                    text="",
                    font=("Segoe UI", 28, "bold"),
                    width=4,
                    height=1,
                    bg="#181825",
                    fg="#cdd6f4",
                    activebackground="#45475a",
                    relief=tk.FLAT,
                    bd=0,
                    command=lambda row=r, col=c: self._handle_click(row, col),
                )
                btn.grid(row=r, column=c, padx=3, pady=3)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

        # Bottom Action Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#1e1e2e")
        btn_frame.pack(fill=tk.X, padx=25, pady=15)

        reset_btn = tk.Button(
            btn_frame,
            text="Reset Game",
            font=("Segoe UI", 10, "bold"),
            bg="#89b4fa",
            fg="#11111b",
            activebackground="#b4befe",
            relief=tk.FLAT,
            padx=12,
            pady=6,
            command=self.reset_game,
        )
        reset_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 6))

        undo_btn = tk.Button(
            btn_frame,
            text="Undo Move",
            font=("Segoe UI", 10, "bold"),
            bg="#45475a",
            fg="#cdd6f4",
            activebackground="#585b70",
            relief=tk.FLAT,
            padx=12,
            pady=6,
            command=self.undo_move,
        )
        undo_btn.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(6, 0))

    def _on_mode_change(self) -> None:
        """Handle toggle between AI and Player vs Player."""
        self.reset_game()
        self._update_scores()

    def _on_diff_change(self, val: str) -> None:
        """Handle AI difficulty setting change."""
        self.ai = MinimaxAI(ai_player=Player.O, difficulty=val)

    def _handle_click(self, row: int, col: int) -> None:
        """Process click event at grid cell (row, col)."""
        if self.game_state.status != GameStatus.IN_PROGRESS:
            return

        if not self.game_state.board.is_empty(row, col):
            return

        # Player move
        curr = self.game_state.current_player
        self.game_state.board.make_move(row, col, curr.value)
        self.game_state.record_move(row, col, curr)
        self._sync_button(row, col)

        self._evaluate_game_step()

        # If AI mode is enabled and it is AI turn
        if (
            self.vs_ai.get()
            and self.game_state.status == GameStatus.IN_PROGRESS
            and self.game_state.current_player == Player.O
        ):
            self.root.after(150, self._ai_move)

    def _ai_move(self) -> None:
        """Calculate and execute AI move."""
        if self.game_state.status != GameStatus.IN_PROGRESS:
            return

        best = self.ai.get_best_move(self.game_state.board)
        if best:
            r, c = best
            self.game_state.board.make_move(r, c, Player.O.value)
            self.game_state.record_move(r, c, Player.O)
            self._sync_button(r, c)
            self._evaluate_game_step()

    def _evaluate_game_step(self) -> None:
        """Evaluate status, check for winners, and transition state."""
        status = Rules.evaluate_status(self.game_state.board)
        self.game_state.status = status

        if status == GameStatus.X_WON:
            self.x_score += 1
            self._highlight_winner(Rules.get_winning_line(self.game_state.board))
            self.status_label.config(text="Player X Wins!", fg="#a6e3a1")
            self._update_scores()
        elif status == GameStatus.O_WON:
            self.o_score += 1
            self._highlight_winner(Rules.get_winning_line(self.game_state.board))
            winner_text = "Player O (AI) Wins!" if self.vs_ai.get() else "Player O Wins!"
            self.status_label.config(text=winner_text, fg="#f38ba8")
            self._update_scores()
        elif status == GameStatus.DRAW:
            self.draw_score += 1
            self.status_label.config(text="It's a Draw!", fg="#f9e2af")
            self._update_scores()
        else:
            self.game_state.switch_player()
            self._update_status_label()

    def _sync_button(self, row: int, col: int) -> None:
        """Update button text and color corresponding to board cell."""
        mark = self.game_state.board.get_cell(row, col)
        btn = self.buttons[row][col]
        btn.config(text=mark)
        if mark == "X":
            btn.config(fg="#89b4fa")
        elif mark == "O":
            btn.config(fg="#f38ba8")
        else:
            btn.config(fg="#cdd6f4")

    def _highlight_winner(self, winning_line: Optional[list[tuple[int, int]]]) -> None:
        """Highlight winning cells with a distinct color."""
        if not winning_line:
            return
        for r, c in winning_line:
            self.buttons[r][c].config(bg="#a6e3a1", fg="#11111b")

    def _update_status_label(self) -> None:
        """Update turn banner text."""
        p = self.game_state.current_player
        name = "Player X" if p == Player.X else ("Player O (AI)" if self.vs_ai.get() else "Player O")
        self.status_label.config(text=f"Turn: {name}", fg="#89b4fa" if p == Player.X else "#f38ba8")

    def _update_scores(self) -> None:
        """Refresh scoreboard text."""
        o_title = "Player O (AI)" if self.vs_ai.get() else "Player O"
        self.score_label.config(
            text=f"Player X: {self.x_score}  |  {o_title}: {self.o_score}  |  Ties: {self.draw_score}"
        )

    def undo_move(self) -> None:
        """Undo last move (or pair of moves if playing against AI)."""
        if not self.game_state.move_history:
            return

        # In AI mode, undo both AI and Human move unless game is over and human made the final move
        num_undo = 2 if (self.vs_ai.get() and len(self.game_state.move_history) >= 2) else 1

        for _ in range(num_undo):
            move = self.game_state.pop_move()
            if move:
                self.game_state.board.undo_move(move.row, move.col)
                self.buttons[move.row][move.col].config(text="", bg="#181825", fg="#cdd6f4")

        self.game_state.status = GameStatus.IN_PROGRESS
        # Set turn back to human if vs AI
        if self.vs_ai.get():
            self.game_state.current_player = Player.X
        else:
            # Recompute player turn based on remaining move count
            self.game_state.current_player = (
                Player.X if len(self.game_state.move_history) % 2 == 0 else Player.O
            )

        # Clear any winning highlight on remaining buttons
        for r in range(3):
            for c in range(3):
                self._sync_button(r, c)
                self.buttons[r][c].config(bg="#181825")

        self._update_status_label()

    def reset_game(self) -> None:
        """Reset the board for a new round."""
        self.game_state.reset()
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text="", bg="#181825", fg="#cdd6f4")
        self._update_status_label()

    def start(self) -> None:
        """Start the Tkinter event loop."""
        self.root.mainloop()


def run_cli_game(mode: str = "ai", difficulty: str = "hard") -> None:
    """Run an interactive CLI session of Tic-Tac-Toe."""
    print("=" * 40)
    print("  Tic-Tac-Toe Software Engineering Suite")
    print("=" * 40)

    game_state = GameState()
    ai = MinimaxAI(ai_player=Player.O, difficulty=difficulty) if mode == "ai" else None

    print(f"Mode: {'Player vs AI (' + difficulty + ')' if mode == 'ai' else 'Player vs Player'}")
    print("Enter row (0-2) and col (0-2) separated by space, or 'q' to quit.\n")

    while game_state.status == GameStatus.IN_PROGRESS:
        print(game_state.board)
        print(f"\nCurrent turn: Player {game_state.current_player.value}")

        if mode == "ai" and game_state.current_player == Player.O and ai:
            print("AI is calculating best move...")
            move = ai.get_best_move(game_state.board)
            if not move:
                break
            r, c = move
            print(f"AI chose: {r} {c}")
        else:
            try:
                user_input = input("Enter [row col]: ").strip()
                if user_input.lower() in ["q", "quit", "exit"]:
                    print("Game aborted by user.")
                    return
                parts = user_input.split()
                if len(parts) != 2:
                    print("Invalid format. Please enter row and column (e.g. '0 1').")
                    continue
                r, c = int(parts[0]), int(parts[1])
            except (ValueError, EOFError):
                print("Invalid input.")
                continue

            if not game_state.board.is_empty(r, c):
                print("Cell already occupied or out of bounds! Try again.")
                continue

        # Execute move
        player = game_state.current_player
        game_state.board.make_move(r, c, player.value)
        game_state.record_move(r, c, player)

        status = Rules.evaluate_status(game_state.board)
        game_state.status = status

        if status == GameStatus.IN_PROGRESS:
            game_state.switch_player()

    print("\n" + "=" * 40)
    print("           GAME OVER")
    print("=" * 40)
    print(game_state.board)
    if game_state.status == GameStatus.X_WON:
        print("\nWinner: Player X!")
    elif game_state.status == GameStatus.O_WON:
        print("\nWinner: Player O!")
    else:
        print("\nResult: It's a Draw!")


def main() -> None:
    """Entry point for CLI or GUI launch."""
    parser = argparse.ArgumentParser(description="Tic-Tac-Toe Software Engineering Suite")
    parser.add_argument("--cli", action="store_true", help="Launch in command-line mode")
    parser.add_argument("--mode", choices=["ai", "pvp"], default="ai", help="Game mode (ai or pvp)")
    parser.add_argument(
        "--diff",
        choices=["easy", "medium", "hard"],
        default="hard",
        help="AI difficulty level",
    )
    args = parser.parse_args()

    if args.cli:
        run_cli_game(mode=args.mode, difficulty=args.diff)
    else:
        try:
            app = TicTacToeApp()
            app.start()
        except tk.TclError:
            # Fallback if DISPLAY is not configured (e.g. headless CI or remote shell)
            print("No graphical display found. Starting CLI mode fallback...")
            run_cli_game(mode=args.mode, difficulty=args.diff)


if __name__ == "__main__":
    main()
