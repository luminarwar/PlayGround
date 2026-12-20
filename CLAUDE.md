# PlayGround — AI Learning Workspace

A shared workspace for learning AI, tracking the industry and becoming job ready.
This file is committed to a **public** GitHub repo — keep it free of personal information.
Personal context about the learner lives in `CLAUDE.local.md` (gitignored).

## Folder map
| Path | Purpose | In git? |
|---|---|---|
| `ROADMAP.md` | Learning path with checkboxes; update as topics are completed or priorities shift | yes |
| `docs/NN-topic/` | One folder per topic: `notes.md` (theory), `practice/` (Jupyter notebooks), `project.md` (mini-build) | yes |
| `docs/_template/` | Copy this to start a new topic | yes |
| `newsbooth/YYYY-MM-DD.md` | Daily AI / startup / jobs news, created by `/newsbooth` | yes |
| `projects/<name>/` | Portfolio-grade builds, written as `.py` files | yes |
| `journal.md` | Personal progress log | **no (private)** |

## How to teach here
- Learner knows basic Python (can read code) and has completed ML + DL fundamentals. Don't re-teach those basics; do quickly refresh anything a new topic depends on.
- OOP is new to the learner: teach it from zero (what an object is, `__init__`, `self`) and don't use classes in examples before the lesson that explains them.
- Functions and OOP need lots of practice: many small exercises (predict, write, bug hunt, refactor, from memory), not just a few.
- Explain intuition first, then the mechanics, then code. Use Mermaid diagrams for architectures and flows.
- Guide practice rather than writing everything: give a scaffold with `# TODO`s, hints, then review the learner's attempt.
- Notebooks (`.ipynb`) for learning in `docs/`; plain `.py` modules for `projects/`.
- End every topic with a small project and 5–10 self-check questions.
- After a session, suggest a one-line entry for `journal.md` and tick items in `ROADMAP.md`.

## Rules
- Never put personal info, API keys or secrets in tracked files. Keys go in `.env` (gitignored).
- News and facts about current events must come from web research with source links — never from memory alone.
- Python env: `venv/` (Python 3.13). Activate with `source venv/bin/activate`.
