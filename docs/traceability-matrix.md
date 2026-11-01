# Requirements Traceability Matrix (RTM)

The Requirements Traceability Matrix correlates user requirements, architectural modules, implementation files, and test suites to verify complete requirement coverage.

| Requirement ID | Requirement Description | Architecture Module | Implementation File | Verification / Test Case | Status |
| --- | --- | --- | --- | --- | --- |
| **FR-01** | 3x3 Board Representation | Domain Layer | `src/core/board.py` | `tests/unit/test_board.py::TestBoard::test_initial_empty_board` | Verified |
| **FR-02** | Move Validation | Domain Layer | `src/core/board.py` | `tests/unit/test_board.py::TestBoard::test_valid_and_invalid_moves` | Verified |
| **FR-03** | Turn Alternation | State Management | `src/core/game_state.py` | `tests/integration/test_game_flow.py::TestGameFlow::test_turn_alternation` | Verified |
| **FR-04** | Win Detection (Rows, Cols, Diagonals) | Rules Engine | `src/core/rules.py` | `tests/unit/test_rules.py::TestRules::test_row_col_diagonal_wins` | Verified |
| **FR-05** | Draw / Tie Detection | Rules Engine | `src/core/rules.py` | `tests/unit/test_rules.py::TestRules::test_draw_condition` | Verified |
| **FR-06** | Minimax Unbeatable AI | AI Engine | `src/core/ai/minimax.py` | `tests/unit/test_minimax.py::TestMinimax::test_ai_never_loses` | Verified |
| **FR-07** | Game State Reset | Domain Layer | `src/core/game_state.py` | `tests/unit/test_board.py::TestBoard::test_board_reset` | Verified |
| **FR-08** | Move History & Undo | Domain Layer | `src/core/game_state.py` | `tests/integration/test_game_flow.py::TestGameFlow::test_undo_move` | Verified |
| **FR-09** | Presentation UI (CLI & GUI) | UI Layer | `src/ui/app.py` | `tests/integration/test_game_flow.py::TestGameFlow::test_full_headless_game_session` | Verified |
| **NFR-01** | Performance (<100ms AI move) | AI Engine | `src/core/ai/minimax.py` | `tests/unit/test_minimax.py::TestMinimax::test_performance_first_move` | Verified |
| **NFR-04** | Automated Test Coverage (>85%) | Quality Assurance | `tests/` | CI Pipeline `pytest --cov=src` | Verified |
