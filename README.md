# Tic-Tac-Toe Software Engineering Suite

A team software-engineering project for designing, building, and testing a usable Tic-Tac-Toe game. The repository keeps product documentation, design work, implementation, tests, meeting records, and reports in one place.

## Team

| Member | Role | Initial responsibility |
| --- | --- | --- |
| Rehan Nazir | Frontend Lead & Solution Architect | Create the GitHub repository and file architecture, record the kickoff meeting, and guide the team on repository use, versioning, and Agile practices. |
| Gulfam Rasheed | UI/UX Designer | Prepare one or two basic game prototypes. |
| M. Hameez | Frontend Developer | Prepare the development folders and files and add basic usable frontend code. |
| Gulfam Hashmi | QA Engineer | Prepare the initial frontend test cases and testing rules. |

## Repository structure

```text
Tic-Tac-Toe-Software-Engineeinrg-Suite/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── user_story.md
│   ├── workflows/
│   │   └── ci.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── docs/
│   ├── adr/
│   │   └── ADR-001-modular-monolith-architecture.md
│   ├── meetings/
│   │   └── 2026-w01-sprint-0-kickoff.md
│   ├── requirements/
│   │   └── srs.md
│   └── traceability-matrix.md
├── src/
│   ├── core/
│   │   ├── ai/
│   │   │   └── minimax.py
│   │   ├── board.py
│   │   ├── game_state.py
│   │   └── rules.py
│   ├── ui/
│   │   └── app.py
│   └── __init__.py
├── tests/
│   ├── integration/
│   │   └── test_game_flow.py
│   └── unit/
│       ├── test_board.py
│       ├── test_minimax.py
│       └── test_rules.py
├── .editorconfig
├── .gitignore
├── README.md
└── requirements-dev.txt
```

Implementation folders will be added by the frontend developer when the technology and initial layout are confirmed. Do not place application code inside `docs/`.

## Getting started

1. Clone the repository.
2. Read [CONTRIBUTING.md](CONTRIBUTING.md) before making changes.
3. Select or create a GitHub issue for the work.
4. Create a short-lived branch from `main`.
5. Commit, push, and open a pull request.

## Project status

The project is in its setup and prototype phase. The kickoff meeting was held on September 12, 2026. See [the kickoff meeting minutes](docs/meetings/2026-09-12-kickoff.md) for decisions and assignments.

## License

See [LICENSE](LICENSE).
