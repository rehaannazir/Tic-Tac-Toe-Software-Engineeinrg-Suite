# ADR-001: Modular Monolith Architecture for Tic-Tac-Toe Suite

## Status
Accepted

## Date
2026-01-05 (Sprint 0)

## Context
We need to design a robust, maintainable, and extensible Tic-Tac-Toe game suite that satisfies course Software Engineering requirements. The system must support:
1. Core game logic (board representation, win/draw condition evaluations, move validation).
2. Pluggable AI engine (Minimax with optimal game-tree traversal).
3. Flexible UI presentation layer (CLI and desktop Graphical User Interface).
4. Automated unit and integration testing.

We evaluated different architectural patterns:
- **Monolithic Script:** Everything in one or two files. (Simple, but violates Single Responsibility, low maintainability, hard to test).
- **Client-Server Microservices:** Overkill for a standalone deterministic board game. High network overhead and deployment complexity.
- **Modular Monolith:** Distinct domain boundaries (`core/`, `core/ai/`, `ui/`) decoupled through clean APIs and state management within a unified package structure.

## Decision
We chose a **Modular Monolith** structure:
- **`src/core/`**: Implements domain models (`Board`, `GameState`) and pure business logic (`Rules`) independent of any I/O or rendering technology.
- **`src/core/ai/`**: Encapsulates decision-making algorithms (Minimax) depending strictly on pure `Board` state queries.
- **`src/ui/`**: Consumes `core` APIs without polluting game logic with presentation-specific concerns.
- **`tests/`**: Separated into `unit` (component-level verification) and `integration` (end-to-end game flow and AI integration).

## Consequences

### Positive
- **High Cohesion & Low Coupling:** Core rules and AI can be tested in headless mode without UI dependencies.
- **Extensibility:** Facilitates swapping out the UI (CLI, Tkinter, Pygame, Web) without altering game rules.
- **Testability:** State transitions and algorithmic correctness (Minimax unbeatability) can be tested deterministically.
- **Ease of Collaboration:** Clear ownership for team members across frontend, AI, and QA responsibilities.

### Negative / Trade-offs
- Slight initial overhead in establishing domain interfaces and directory structure.
