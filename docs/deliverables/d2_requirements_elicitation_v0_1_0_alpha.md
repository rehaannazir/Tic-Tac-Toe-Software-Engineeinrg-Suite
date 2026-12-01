# SE Fall 2026 — Project Deliverable (D2): Requirements Elicitation

**Project Title:** Modular Tic-Tac-Toe Engineering Suite  
**Document Version:** `v0.1.0-alpha` (Sprint 1 Baseline)  
**Repository:** `https://github.com/rehaannazir/Tic-Tac-Toe-Software-Engineeinrg-Suite`  
**Course:** Software Engineering (Fall 2026) — PUCIT, University of the Punjab  
**Date:** December 1, 2026  

---

## 1. Scope Statement

This document outlines the initial user requirements elicited during Sprint 1 for the **Modular Tic-Tac-Toe Engineering Suite**, developed as a reference software engineering component for the Fall 2026 Software Engineering course at the Punjab University College of Information Technology (PUCIT), University of the Punjab, Lahore. Founded in 1882, the University of the Punjab is Pakistan's oldest and largest public research university, with PUCIT serving as its premier computing faculty.

The purpose of this deliverable is to capture stakeholder needs, define primary user classes through grounded personas, and formalize initial requirements as actionable Agile User Stories. Rather than prioritizing visual complexity, the system emphasizes clean architectural decoupling (separating core domain rules from UI presentation), deterministic game state validation, and automated verification readiness so downstream teams can extend or integrate the engine seamlessly.

For the initial `v0.1.0-alpha` release, the scope is strictly bounded to local two-player gameplay on a standard 3x3 grid, deterministic win/draw state evaluation, and session reset controls. Advanced features elicited during stakeholder interviews—including Minimax AI opponents, adjustable difficulty tiers, accessibility themes, and persistent match telemetry—are documented in the Product Backlog for `v0.2.0-beta` and `v1.0.0`.

---

## 2. User Classes & Personas

### Persona 1: Umer Farooq — Casual Student Player (Primary End User)
Umer, 20, is a 5th-semester BS Data Science student at PUCIT who frequently takes short 5-minute mental breaks between back-to-back programming labs and lectures. He uses a mid-range Windows laptop and dislikes bloated desktop applications that take seconds to load or require account registration. When playing quick strategy games with a lab partner sitting next to him, Umer expects zero-lag turn transitions, unmistakable visual feedback when a player wins or draws, and an instant reset button to start a rematch without navigating nested menus.

### Persona 2: Ayesha Siddiqui — Peer Integration Developer & QA Evaluator (Secondary Technical User)
Ayesha, 21, is a fellow Software Engineering student whose team is tasked with consuming and auditing external game components in later project phases. She interacts with the software primarily through its repository, automated test harness, and programmatic interfaces rather than the graphical window. Ayesha needs the core game rules and board state logic to operate completely independently of UI libraries so she can import the engine into automated Pytest suites, verify edge cases (such as invalid moves or full-board draws), and trace every implemented behavior back to a documented requirement ID.

---

## 3. User Requirements (User Stories)

All elicited requirements are formatted as standard Agile User Stories and prioritized using the MoSCoW method to distinguish the immediate `v0.1.0-alpha` vertical slice from subsequent sprint increments.

### Sprint 1 Scope (`v0.1.0-alpha` — Must Have)

* **REQ-USR-01 (Board Initialization & Reset):**  
  *As a* casual player, *I want* the game board to start completely empty and provide a one-click reset option, *so that* I can immediately begin a fresh match or restart after a game ends.  
  * **Target Release:** `v0.1.0-alpha` | **Priority:** Must Have

* **REQ-USR-02 (Turn-Based Move Placement):**  
  *As a* player in a local two-player match, *I want* to place my designated marker (`X` or `O`) on any unoccupied cell on my turn while preventing overwrites on occupied cells, *so that* game rules are strictly enforced.  
  * **Target Release:** `v0.1.0-alpha` | **Priority:** Must Have

* **REQ-USR-03 (Instant Win & Draw Detection):**  
  *As a* player, *I want* the system to automatically detect three-in-a-row victories (horizontal, vertical, or diagonal) or full-board draws immediately after a move, *so that* the match concludes accurately without manual scorekeeping.  
  * **Target Release:** `v0.1.0-alpha` | **Priority:** Must Have

* **REQ-USR-04 (Decoupled Headless Core Engine):**  
  *As a* peer developer and QA evaluator, *I want* the board state and rule validation logic to be completely isolated from GUI frameworks, *so that* I can run automated unit tests headlessly via CLI and CI pipelines.  
  * **Target Release:** `v0.1.0-alpha` | **Priority:** Must Have

### Backlog Scope (`v0.2.0-beta` / `v1.0.0` — Should & Could Have)

* **REQ-USR-05 (Unbeatable Minimax AI Opponent):**  
  *As a* solo player, *I want* to play against an optimal Minimax AI opponent when no second human player is available, *so that* I can practice against an unbeatable strategy.  
  * **Target Release:** `v0.2.0-beta` | **Priority:** Should Have

* **REQ-USR-06 (Selectable AI Difficulty Levels):**  
  *As a* casual player, *I want* to switch between Easy, Medium, and Unbeatable AI modes, *so that* the challenge matches my skill level.  
  * **Target Release:** `v0.2.0-beta` | **Priority:** Should Have

* **REQ-USR-07 (High-Contrast Accessibility Mode):**  
  *As a* visually impaired or colorblind player, *I want* a high-contrast visual theme and keyboard navigation controls, *so that* I can play comfortably without relying solely on color cues.  
  * **Target Release:** `v1.0.0` | **Priority:** Should Have

* **REQ-USR-08 (Local Match History & Statistics):**  
  *As a* competitive player, *I want* my win, loss, and draw counts saved locally across sessions, *so that* I can track my performance over time.  
  * **Target Release:** `v1.0.0` | **Priority:** Could Have

* **REQ-USR-09 (Undo Last Move):**  
  *As a* solo player learning strategy, *I want* to undo my last move before a terminal win/draw occurs, *so that* I can recover from accidental clicks.  
  * **Target Release:** `v1.0.0` | **Priority:** Could Have

---

## 4. Document Changelog

| Version | Date | Author(s) | Summary of Changes |
| :--- | :--- | :--- | :--- |
| `v0.1.0-alpha` | 2026-12-01 | Rehan Nazir, Gulfam Hashmi, Muhammad Hameez, Gulfam Rasheed | Initial D2 baseline for Sprint 1: Defined PUCIT project scope, created two grounded User Personas, and formalized 9 User Stories separated into `v0.1.0-alpha` and future sprint backlogs. |

---

## 5. Individual Contributions Note

Per the D2 course specification, individual grading is not applied to this initial elicitation submission; all four group members collaborated on stakeholder analysis, persona drafting, and user story refinement during Sprint 1 Planning.