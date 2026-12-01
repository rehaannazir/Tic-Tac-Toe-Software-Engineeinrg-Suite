# SE Fall 2026 — Project Deliverable (D3): System Architecture & Software Requirements Specification (SRS)

**Project Title:** Modular Tic-Tac-Toe Engineering Suite  
**Document Version:** `v0.1.0-alpha` (Sprint 1 Baseline)  
**Target Platform:** Python 3.10+ (Headless Core Engine & Desktop Presentation Layer)  
**Repository:** `https://github.com/rehaannazir/Tic-Tac-Toe-Software-Engineeinrg-Suite`  
**Course:** Software Engineering (Fall 2026) — PUCIT, University of the Punjab  
**Date:** December 1, 2026  

---

## Group Contact Information & Fluid Engineering Roles

In alignment with Deliverable D1 team governance guidelines, the group avoids rigid developer-versus-documenter silos. Every member contributes across code, automated testing, and documentation while owning a primary technical domain for Sprint 1:

| Member Name | Roll Number | Academic Email | Sprint 1 Primary Focus & Fluid Responsibilities |
| :--- | :--- | :--- | :--- |
| **Rehan Nazir** *(Team Lead)* | `BSDSF24A042` | `bsdsf24a042@pucit.edu.pk` | Systems Architecture, CI/CD Governance, Controller Wiring (`FR-01`, `FR-02`, `NFR-01`, `NFR-02`, `NFR-07`) |
| **Gulfam Hashmi** | `BSDSF24A034` | `bsdsf24a034@pucit.edu.pk` | Core Board State, Move Validation & Unit Testing (`FR-03`, `FR-04`, `NFR-03`, `NFR-08`, `NFR-12`) |
| **Muhammad Hameez** | `BSDSF24A002` | `bsdsf24a002@pucit.edu.pk` | Terminal Rules Engine, Traceability & Verification (`FR-05`, `FR-06`, `NFR-04`, `NFR-09`, `NFR-10`) |
| **Gulfam Rasheed** | `BSDSF24A040` | `bsdsf24a040@pucit.edu.pk` | UI/UX Presentation Layer, Wireframes & Smoke Testing (`FR-07`, `FR-08`, `NFR-05`, `NFR-06`, `NFR-11`) |

---

## 1. Scope Statement

The **Modular Tic-Tac-Toe Engineering Suite** is an open-architecture, cross-platform software system engineered to demonstrate disciplined Agile process execution, end-to-end requirement traceability, and strict component modularity. While classic Tic-Tac-Toe provides an accessible problem domain, the primary engineering objective of this system is to serve as a clean, testable reference implementation built using Model-View-Controller (MVC) decoupling, deterministic state modeling, and automated Continuous Integration (CI) quality gates.

The architecture centers on a decoupled, headless core engine (`src/core/`) responsible for managing the 3x3 board matrix, enforcing turn invariants, evaluating terminal win/draw conditions, and supporting pluggable AI decision modules in subsequent releases. Surrounding the core domain is a lightweight controller (`src/controller/`) that mediates state transitions and an event-driven presentation layer (`src/ui/`). Because the core engine contains zero graphical dependencies, external teams in future project phases can integrate or test the game logic directly via Python APIs or automated CLI test runners.

For the **`v0.1.0-alpha`** milestone, development focuses strictly on the foundational vertical slice: board initialization/reset (`FR-01`), validated two-player turn execution (`FR-02`), and deterministic win/draw evaluation (`FR-03`). Extended capabilities specified in this SRS—including Minimax AI (`FR-04`), dynamic difficulty tiers (`FR-05`), high-contrast accessibility themes (`FR-06`), persistent JSON telemetry (`FR-07`), and move rollback (`FR-08`)—are formally baselined here for implementation in `v0.2.0-beta` and `v1.0.0`. Networked multiplayer and cloud databases are permanently out of scope.

---

## 2. Definitions & System Vocabulary

To eliminate ambiguity across developers, testers, and peer integration teams, the following technical terms and rules are formally defined:

| Term / Identifier | Technical Definition & Domain Meaning |
| :--- | :--- |
| **Board / Grid** | A 3x3 two-dimensional matrix data structure containing 9 cells, indexed by zero-based coordinates `(row, col)` where `row` and `col` are integers in `{0, 1, 2}`. |
| **Marker / Token** | The discrete symbol representing cell ownership: `'X'` for Player 1, `'O'` for Player 2 / AI, and `None` (or `EMPTY`) for an unplayed cell. |
| **Turn Invariant** | The strict state constraint requiring players to alternate turns (`Player[t+1] != Player[t]`), with Marker `'X'` always executing the opening move of a new match. |
| **Ply** | A single half-move executed by one player (one marker placement). A standard 3x3 match contains a minimum of 5 plies for a win and a maximum of 9 plies. |
| **Terminal State** | Any board configuration where gameplay stops: either a **Win State** (3 identical non-empty markers aligned across a row, column, or diagonal) or a **Draw State** (all 9 cells filled with no winning alignment). |
| **Minimax Algorithm** | A recursive adversarial game-tree search algorithm that selects optimal moves by maximizing the AI's utility (`+10` for win, `-10` for loss, `0` for draw) assuming rational opponent play. |
| **Headless Engine** | Executing the core game domain (`src/core/`) purely in memory via Python/Pytest without launching any GUI window or requiring display drivers. |

### Official Game & Tournament Rules
1. **Rule 1 (Board Geometry):** All matches are played on a 3x3 grid consisting of exactly 9 discrete cells.
2. **Rule 2 (Turn Execution):** Player `'X'` moves first, followed alternately by Player `'O'`. Markers may only be placed in `EMPTY` cells and cannot be moved or overwritten once placed.
3. **Rule 3 (Win Condition):** The first player to place three identical markers consecutively along any of the 8 winning lines (3 horizontal rows, 3 vertical columns, or 2 main diagonals) wins immediately.
4. **Rule 4 (Draw Condition):** If all 9 cells become occupied without either player satisfying Rule 3, the match terminates immediately as a Draw.
5. **Rule 5 (Tournament Scoring):** In multi-round tournament play, a Win awards `1.0` point, a Draw awards `0.5` points, and a Loss awards `0.0` points.

---

## 3. Components and System Architecture

The system follows a decoupled **Model-View-Controller (MVC)** architecture partitioned into isolated packages so business rules remain completely independent of presentation logic.

```text
+-----------------------------------+       Click / Input Events        +-----------------------------------+
|       UI Presentation Layer       | --------------------------------> |      Game Controller Layer        |
|            (src/ui/)              |                                   |        (src/controller/)          |
|  - Grid Canvas & Cell Buttons     | <-------------------------------- |  - Input Dispatcher               |
|  - Status & Turn Banner           |       Render State Payloads       |  - Session Lifecycle Manager      |
+-----------------------------------+                                   +-----------------------------------+
                                                                                  |               ^
                                                                     Execute Move |               | Board State &
                                                                     & Reset Cmds |               | Terminal Status
                                                                                  v               |
                                                                        +-----------------------------------+
                                                                        |        Core Domain Engine         |
                                                                        |           (src/core/)             |
                                                                        |  - Board Matrix & Turn Invariant  |
                                                                        |  - Win / Draw Rules Evaluator     |
                                                                        |  - Minimax AI (v0.2.0-beta+)      |
                                                                        +-----------------------------------+
```

### Subsystem Responsibilities & Interface Boundaries

| Subsystem / Module | Core Responsibilities | Inputs Received | Outputs Generated |
| :--- | :--- | :--- | :--- |
| **Core Board & State Engine** (`src/core/board.py`) | Maintains 3x3 board matrix, enforces turn alternation, validates cell bounds/availability, and manages board resets. | Coordinates `(row, col)`, reset commands | Updated board matrix, active player token, move validity status |
| **Rules & Terminal Evaluator** (`src/core/rules.py`) | Evaluates all 8 winning lines and full-board draw states immediately after each valid move. | Current 3x3 board matrix, move count | Game status (`IN_PROGRESS`, `WIN_X`, `WIN_O`, `DRAW`), winning line vector |
| **AI Decision Engine** (`src/core/ai/minimax.py`) | *(Target: `v0.2.0-beta`)* Executes recursive Minimax search with adjustable difficulty strategies. | Current board matrix, AI marker, difficulty tier | Optimal move coordinate `(row, col)` |
| **Game Controller** (`src/controller/game.py`) | Mediates between UI events and Core Engine; prevents moves after terminal states; coordinates turn transitions. | UI click events `(row, col)`, new game triggers | Immutable view-state dictionary (grid, status message, active turn) |
| **UI Presentation Layer** (`src/ui/app.py`) | Renders the 3x3 interactive grid, turn indicator, and victory/draw alerts; contains zero game logic. | View-state dictionary from Controller | Raw user click coordinates and reset button signals |

---

## 4. Functional Requirements Specification

Each group member authored two formal functional requirements. Requirements tagged **`[v0.1.0-alpha]`** constitute the active Sprint 1 implementation target; requirements tagged **`[Backlog]`** are baselined for subsequent sprints.

### FR-01: Grid Initialization & Session Reset `[v0.1.0-alpha]`
* **Author / Owner:** Rehan Nazir (`BSDSF24A042`) | **Priority:** Must Have
* **Primary Actor:** Human Player
* **Description:** Resets all 9 grid cells to `EMPTY`, sets the ply counter to `0`, assigns the active turn to Player `'X'`, and unlocks board input.
* **Trigger:** Application startup or player clicking the "New Game" / "Reset" control.
* **Preconditions:** Application runtime is initialized.
* **Postconditions:** Board state equals a 3x3 matrix of `None` values; `active_player == 'X'`; `status == 'IN_PROGRESS'`.
* **Normal Flow:**
  1. Player triggers "New Game".
  2. Controller invokes `board.reset()`.
  3. Core Engine clears all 9 cells, resets move history, and sets `active_player = 'X'`.
  4. Controller emits clean view state to UI Presentation Layer.
  5. UI clears all cell labels and displays `"Player X's Turn"`.
* **Alternative Flows:**
  * *2a. Reset Mid-Match:* If triggered while a game is in progress, the current match terminates immediately without recording a win/loss, and a fresh board initializes.
* **Exceptions:**
  * *E-01 (State Reset Failure):* If internal state reinitialization fails, Controller raises `StateInitializationError` and logs diagnostic details.

### FR-02: Turn-Based Move Validation & Placement `[v0.1.0-alpha]`
* **Author / Owner:** Rehan Nazir (`BSDSF24A042`) | **Priority:** Must Have
* **Primary Actor:** Active Player (`'X'` or `'O'`)
* **Description:** Validates target cell coordinates `(row, col)`, places the active player's marker if the cell is unoccupied and the game is active, and toggles the active turn.
* **Trigger:** Player selects a cell `(row, col)` via UI click or API call.
* **Preconditions:** Game status is `IN_PROGRESS`; `0 <= row <= 2` and `0 <= col <= 2`.
* **Postconditions:** Cell `(row, col)` stores `active_player`; ply count increments by 1; active player toggles (`'X' -> 'O'` or `'O' -> 'X'`).
* **Normal Flow:**
  1. Controller receives move request `(row, col)`.
  2. Core Engine verifies game is not in a terminal state and `board[row][col] is None`.
  3. Core Engine writes `active_player` into `board[row][col]` and increments `move_count`.
  4. Core Engine invokes `FR-03` terminal evaluation.
  5. If status remains `IN_PROGRESS`, Core Engine toggles `active_player`.
  6. UI renders the placed marker and updates the turn banner.
* **Alternative Flows:**
  * *2a. Occupied Cell:* If `board[row][col]` is already occupied, Core Engine rejects the move (`returns False`), preserves board state, and keeps the current player's turn active.
  * *2b. Terminal Board:* If game status is already `WIN` or `DRAW`, move request is ignored.
* **Exceptions:**
  * *E-02 (Out-of-Bounds Coordinate):* If `row` or `col` is outside `0..2`, Core Engine raises `ValueError("Coordinates out of bounds")`.

### FR-03: Deterministic Win & Draw Evaluation `[v0.1.0-alpha]`
* **Author / Owner:** Gulfam Hashmi (`BSDSF24A034`) | **Priority:** Must Have
* **Primary Actor:** Core Rules Engine
* **Description:** Evaluates the 3x3 board immediately after every valid marker placement to detect three-in-a-row victories across all 8 winning vectors or full-board draw states.
* **Trigger:** Successful marker placement in `FR-02` (Step 4).
* **Preconditions:** A valid move has just been committed to the board matrix.
* **Postconditions:** Game status updates to `WIN_X`, `WIN_O`, `DRAW`, or remains `IN_PROGRESS`; board locks upon any terminal state.
* **Normal Flow (Win):**
  1. Rules Engine checks all 3 rows, 3 columns, and 2 diagonals for 3 identical non-null markers.
  2. Upon detecting a match, Rules Engine returns terminal status (`WIN_X` or `WIN_O`) along with the winning cell coordinates.
  3. Controller locks further board moves.
  4. UI highlights the winning line and displays `"Player X Wins!"` or `"Player O Wins!"`.
* **Alternative Flows:**
  * *1a. Draw State:* If no winning line exists and `move_count == 9`, Rules Engine returns `DRAW`; UI displays `"Match Ended in a Draw"`.
* **Exceptions:**
  * *E-03 (Corrupt Board Dimensions):* If passed a matrix not equal to 3x3, Rules Engine raises `InvalidBoardDimensionError`.

### FR-04: Optimal Unbeatable Minimax AI Engine `[Backlog: v0.2.0-beta]`
* **Author / Owner:** Gulfam Hashmi (`BSDSF24A034`) | **Priority:** Should Have
* **Primary Actor:** AI Decision Engine
* **Description:** Computes the mathematically optimal counter-move using recursive Minimax search so the AI never loses in Expert mode.
* **Trigger:** Turn switches to AI marker `'O'` in Single-Player mode while status is `IN_PROGRESS`.
* **Preconditions:** At least one `EMPTY` cell exists on the board.
* **Postconditions:** Optimal coordinate `(row, col)` is returned within `<= 200 ms` and applied via `FR-02`.
* **Normal Flow:**
  1. Controller invokes `MinimaxAI.get_best_move(board, ai_marker='O')`.
  2. Algorithm recursively evaluates available cells, scoring terminal wins `+10 - depth`, losses `-10 + depth`, and draws `0`.
  3. Highest-scoring coordinate is returned and executed through `FR-02`.
* **Alternative Flows:**
  * *1a. First-Move Optimization:* On an empty board, AI immediately selects center `(1, 1)` or corner `(0, 0)` in `O(1)` time.
* **Exceptions:**
  * *E-04 (Terminal Board Invocation):* Raises `NoValidMovesError` if called when `move_count == 9`.

### FR-05: Dynamic AI Difficulty Tier Selection `[Backlog: v0.2.0-beta]`
* **Author / Owner:** Muhammad Hameez (`BSDSF24A002`) | **Priority:** Should Have
* **Primary Actor:** Human Player
* **Description:** Enables switching between Novice (random legal move), Intermediate (win/block heuristic), and Expert (full Minimax) AI strategies.
* **Trigger:** Player selects a difficulty option in the game controls.
* **Preconditions:** Single-player mode is active.
* **Postconditions:** Controller updates the active AI strategy instance for subsequent AI turns.
* **Normal Flow:**
  1. Player selects desired tier from difficulty selector.
  2. Controller binds the corresponding strategy class (`RandomStrategy`, `HeuristicStrategy`, or `MinimaxStrategy`).
  3. UI displays active difficulty badge.
* **Alternative Flows:**
  * *1a. Mid-Game Switch:* Changing difficulty mid-match updates behavior starting on the AI's next turn without resetting the board.
* **Exceptions:**
  * *E-05 (Invalid Difficulty Key):* Defaults safely to `MinimaxStrategy` if an unrecognized tier string is passed.

### FR-06: High-Contrast Accessibility Mode `[Backlog: v1.0.0]`
* **Author / Owner:** Muhammad Hameez (`BSDSF24A002`) | **Priority:** Should Have
* **Primary Actor:** Human Player (Accessibility User)
* **Description:** Toggles a WCAG 2.1 Level AA compliant high-contrast visual theme and keyboard cell navigation (`1–9` keys).
* **Trigger:** Player clicks the High-Contrast toggle button or presses `Alt + H`.
* **Preconditions:** UI window is active.
* **Postconditions:** Color palette switches to high-contrast dark background (`#0F172A`) with high-luminance markers (`>= 7:1` contrast ratio).
* **Normal Flow:**
  1. Player activates High-Contrast toggle.
  2. UI reloads theme tokens across all grid buttons and banners without mutating Core Engine state.
* **Alternative Flows:**
  * *1a. Keyboard Play:* Pressing keys `1` through `9` maps directly to grid cells `(0,0)` through `(2,2)`.
* **Exceptions:**
  * *E-06 (Theme Token Missing):* Falls back to default system palette and logs a UI warning.

### FR-07: Local Match Telemetry & Statistics Persistence `[Backlog: v1.0.0]`
* **Author / Owner:** Gulfam Rasheed (`BSDSF24A040`) | **Priority:** Could Have
* **Primary Actor:** Persistence Service
* **Description:** Appends completed match outcomes (`WIN_X`, `WIN_O`, `DRAW`, total plies, timestamp) to a local `stats.json` file and displays cumulative win/loss statistics.
* **Trigger:** Match enters a terminal state in `FR-03`.
* **Preconditions:** Local filesystem permits write access in the application data folder.
* **Postconditions:** `stats.json` is atomically updated with the completed match record.
* **Normal Flow:**
  1. Controller sends terminal match summary to `StatsStorage.record_match()`.
  2. Storage module reads `stats.json`, increments totals, and writes updated JSON to disk.
* **Alternative Flows:**
  * *2a. First Run:* If `stats.json` does not exist, a clean schema file is automatically created.
* **Exceptions:**
  * *E-07 (Corrupted JSON / Permission Denied):* Catches `IOError`/`JSONDecodeError`, resets in-memory session stats gracefully, and never interrupts gameplay.

### FR-08: Transactional Move Rollback (Undo Ply) `[Backlog: v1.0.0]`
* **Author / Owner:** Gulfam Rasheed (`BSDSF24A040`) | **Priority:** Could Have
* **Primary Actor:** Human Player
* **Description:** Reverts the last placed move (1 ply in Two-Player mode; 2 plies in Single-Player AI mode) using the Core Engine move history stack.
* **Trigger:** Player clicks "Undo" or presses `Ctrl + Z`.
* **Preconditions:** Game status is `IN_PROGRESS` and move history stack contains at least 1 ply (2-player) or 2 plies (vs AI).
* **Postconditions:** Reverted cell(s) return to `EMPTY`; ply counter decrements; active turn restores cleanly.
* **Normal Flow:**
  1. Player triggers Undo.
  2. Core Engine pops move coordinate(s) from `move_history` stack and sets those cells back to `None`.
  3. UI re-renders cleared cells and updates turn banner.
* **Alternative Flows:**
  * *1a. Undo Disabled:* When history stack is empty or game has ended, Undo control remains disabled.
* **Exceptions:**
  * *E-08 (Empty Stack Underflow):* Engine ignores rollback call and returns `False` without raising an unhandled exception.

---

## 5. Non-Functional Requirements (NFR)

Each group member authored three measurable quality constraints aligned with the system architecture and automated verification pipeline:

| ID | Quality Attribute | Verifiable Requirement Statement & Target Metric | Author & Owner |
| :--- | :--- | :--- | :--- |
| **NFR-01** | Performance (Move Latency) | Core engine move validation and state update (`FR-02`, `FR-03`) shall complete in `<= 20 ms` per turn. | Rehan Nazir |
| **NFR-02** | Algorithmic Efficiency | Minimax AI move computation (`FR-04`) shall execute within `<= 200 ms` at full search depth (9 plies). | Rehan Nazir |
| **NFR-03** | Fault Tolerance | Core engine modules (`src/core/`) shall produce zero unhandled crashes on invalid coordinates or occupied-cell inputs (`100%` graceful rejection). | Gulfam Hashmi |
| **NFR-04** | Reliability & Recovery | If `stats.json` is missing or corrupted, the storage subsystem shall recover to default zeroed counters within `<= 50 ms` without crashing. | Muhammad Hameez |
| **NFR-05** | Accessibility (Contrast) | UI text and board markers shall maintain a minimum contrast ratio of `>= 4.5:1` (standard) and `>= 7.0:1` (high-contrast) per WCAG 2.1 AA. | Gulfam Rasheed |
| **NFR-06** | Usability (Distinction) | Player markers `'X'` and `'O'` shall be distinguishable by distinct geometric shapes in addition to color to support colorblind users. | Gulfam Rasheed |
| **NFR-07** | Architectural Modularity | Packages inside `src/core/` shall contain zero imports from UI libraries (`tkinter`, `pygame`, `PyQt`) and run headlessly via CLI/Pytest. | Rehan Nazir |
| **NFR-08** | Code Maintainability | All Python source and test files shall pass `flake8` static linting with zero errors (max line length `88` characters). | Gulfam Hashmi |
| **NFR-09** | Testability & Coverage | Automated `pytest` unit tests shall achieve `>= 85%` statement and branch coverage across `src/core/` prior to merging into `develop`. | Muhammad Hameez |
| **NFR-10** | CI/CD Process Gate | Every Pull Request targeting `develop` or `main` must pass automated GitHub Actions CI checks (linting + unit tests) and receive `>= 1` peer review approval. | Muhammad Hameez |
| **NFR-11** | Cross-Platform Portability | The application shall run identically on Windows 10/11, macOS, and Ubuntu Linux using Python 3.10+ standard libraries. | Gulfam Rasheed |
| **NFR-12** | Resource Footprint | Idle application RAM usage shall remain `<= 60 MB` RSS, and total repository source footprint (excluding virtual environments) shall remain `<= 15 MB`. | Gulfam Hashmi |

---

## 6. Document Changelog

| Version | Date | Contributor(s) | Summary of Changes |
| :--- | :--- | :--- | :--- |
| `v0.1.0-alpha` | 2026-12-01 | Rehan Nazir, Gulfam Hashmi, Muhammad Hameez, Gulfam Rasheed | Initial D3 System Architecture & SRS baseline: Established MVC component boundaries, defined vocabulary/rules, specified 8 Functional Requirements (`FR-01`–`FR-08`) with `v0.1.0-alpha` scope tags, defined 12 measurable NFRs (`NFR-01`–`NFR-12`), and mapped individual member ownership. |

---

## 7. Individual Contributions & Traceability Matrix

Per the Deliverable D3 rubric, each student authored **2 Functional Requirements** and **3 Non-Functional Requirements**:

| Student Name | Roll Number | Authored Functional Requirements (2) | Authored Non-Functional Requirements (3) |
| :--- | :--- | :--- | :--- |
| **Rehan Nazir** | `BSDSF24A042` | `FR-01` (Grid Initialization & Reset)<br>`FR-02` (Turn Move Validation & Placement) | `NFR-01` (Move Latency `<= 20 ms`)<br>`NFR-02` (Minimax Latency `<= 200 ms`)<br>`NFR-07` (Headless Core Modularity) |
| **Gulfam Hashmi** | `BSDSF24A034` | `FR-03` (Win & Draw Evaluation)<br>`FR-04` (Minimax AI Execution) | `NFR-03` (Zero Unhandled Crashes)<br>`NFR-08` (Flake8 PEP 8 Compliance)<br>`NFR-12` (Memory Budget `<= 60 MB`) |
| **Muhammad Hameez** | `BSDSF24A002` | `FR-05` (Dynamic AI Difficulty Tiers)<br>`FR-06` (High-Contrast Accessibility Mode) | `NFR-04` (Storage Fault Recovery)<br>`NFR-09` (Pytest Coverage `>= 85%`)<br>`NFR-10` (GitHub Actions CI Quality Gate) |
| **Gulfam Rasheed** | `BSDSF24A040` | `FR-07` (Match Telemetry & Stats)<br>`FR-08` (Transactional Move Rollback) | `NFR-05` (WCAG 2.1 AA Contrast)<br>`NFR-06` (Geometric Marker Distinction)<br>`NFR-11` (Cross-Platform Portability) |