# STATUS

## What was built

`chess-endgame-drills` — a small, local-first Python CLI for drilling chess
endgames from FEN positions (chess_endgame-drills-cli).

- Four bundled endgame drills in `drills.json`: king-and-pawn-vs-king,
  king-and-rook-vs-king, king-and-queen-vs-king, and a king-and-pawn draw
  defense drill. Each has a FEN, a name, and a plain-English goal.
- `chess_endgame_drills/drills.py`: drill loading, SAN move validation via
  python-chess, and local progress tracking (correct, incorrect, repetition
  counts, last move) persisted to a JSON state file (default
  `.drill_progress.json` in the current folder). No network, no accounts, no
  secrets.
- `chess_endgame_drills/cli.py`: `list`, `run <id> [--max-rounds N]`, and
  `stats <id>` commands, plus `--drills` and `--state` overrides.
- `tests/test_move_validation.py`: 10 tests for move validation (legal moves
  accepted, illegal moves and bad syntax rejected, castling, check, progress
  accounting).
- `LICENSE`: MIT, copyright line exactly
  `Copyright (c) 2026 Asdale Dynamics, LLC`.
- `README.md`: Usage section with copy-paste commands, drills file format, test
  command, license, and credit to Asdale Dynamics, LLC.
- `idea.md`: problem/who/today/alternatives/why-this-wins with VERDICT: BUILD.

## How to run

```bash
pip install -e .
chess-drills list
chess-drills run kpk
chess-drills run krk --max-rounds 5
chess-drills stats kpk
python -m chess_endgame_drills run kqk
```

Moves are entered in SAN (e.g. `Kd4`, `O-O`, `Re1+`). Type `quit` to stop,
`board` to reprint, `stats` mid-session.

## Verification results

- `pytest`: 10 passed, 0 failed (run offline).
- Manual CLI run: `list`, `run kpk` with a correct move, mid-session `stats`,
  and `quit` all worked; progress was written to `.drill_progress.json` and
  reloaded on the next run.
- `python-chess` 1.11.2 and pytest 9.1.1 are the only dependencies.

## Known gaps

- The driller is position practice: the user plays moves for the side to move
  after each of their own moves (no chess engine opponent, no automatic best
  reply).
- One JSON state file per folder; no PGN export, no drill scheduling, no
  spaced repetition.
- drills.json must remain valid JSON; malformed FENs surface python-chess
  errors at load time.
