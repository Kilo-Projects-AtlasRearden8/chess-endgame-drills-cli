# Chess Endgame Drills

A small, local-first Python CLI for drilling chess endgames from FEN positions.
Enter moves in SAN, and the tool validates every move against the position,
tracks your correct and incorrect attempts, and records repetition counts in a
local JSON file. No account, no network, no cloud.

Built by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana) — plain-English,
beginner-friendly tools for people learning on their own.

## Usage

Install in editable mode so the `chess-drills` command is available:

```bash
pip install -e .
```

List the bundled endgame drills:

```bash
chess-drills list
```

Run a drill interactively (moves in SAN, e.g. `e4`, `Nf3`, `O-O`):

```bash
chess-drills run kpk
```

Limit a session to a number of correct moves:

```bash
chess-drills run krk --max-rounds 5
```

View your local progress for a drill (stored in `.drill_progress.json`):

```bash
chess-drills stats kpk
```

Use a custom drills file or state file:

```bash
chess-drills --drills my-drills.json --state progress.json list
chess-drills --drills my-drills.json --state progress.json run kpk
```

Or run as a module:

```bash
python -m chess_endgame_drills run kqk
```

## How it works

1. `list` shows the bundled drills, each with a FEN position and a goal.
2. `run <id>` prints the board, asks for your move in SAN, validates it with
   [`python-chess`](https://pypi.org/project/chess/), and applies legal moves.
3. Every attempt is recorded locally: correct count, incorrect count, and
   repetition count per drill. Progress lives in `.drill_progress.json` in the
   current folder unless you pass `--state`.
4. Type `quit` to stop, `board` to reprint the position, or `stats` mid-session.

## Drills file format

`drills.json` is a list of objects:

```json
[
  {
    "id": "kpk",
    "fen": "8/8/8/8/8/4K3/4p3/4k3 w - - 0 1",
    "name": "King and pawn versus king",
    "goal": "Promote the pawn without stalemating the black king"
  }
]
```

Add your own FEN positions to a new JSON file and pass it with `--drills`.

## Tests

```bash
pytest
```

Tests cover move validation: legal SAN moves are accepted, illegal moves and
bad syntax are rejected, and every legal move from a position validates.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## Credit

Built and maintained by Asdale Dynamics, LLC — Dylan Asdale, registered nurse
turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed Oct
2026). Plain-English AI education and beginner-friendly tools:
dylanasdale.github.io
