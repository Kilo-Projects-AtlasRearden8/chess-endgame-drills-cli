"""Command-line interface for chess endgame drills."""

from __future__ import annotations

import argparse
import sys
from typing import Optional, Sequence

import chess

from .drills import DEFAULT_STATE_FILE, Attempt, Drill, Progress, load_drills, validate_move


def print_board(board: chess.Board) -> None:
    print()
    print(board)
    print()
    print(f"FEN:      {board.fen()}")
    print(f"To move:  {'White' if board.turn else 'Black'}")


def cmd_list(drills: Sequence[Drill]) -> int:
    print("Available endgame drills:")
    for d in drills:
        print(f"  {d.id:<20s} {d.name}")
        if d.goal:
            print(f"{'':22s} goal: {d.goal}")
    return 0


def cmd_run(drill: Drill, state_file: str, max_rounds: Optional[int]) -> int:
    board = drill.board()
    progress = Progress.load(state_file)
    rounds = 0
    print(f"Drill: {drill.name} ({drill.id})")
    print(f"Goal: {drill.goal}" if drill.goal else "Goal: play the best endgame moves you can.")
    print("Enter moves in SAN (e.g. e4, Nf3, O-O).")
    print("Commands: quit / q  |  board / b  |  stats")
    while True:
        if board.is_game_over():
            print("Game over. Result:", board.result())
            break
        if max_rounds is not None and rounds >= max_rounds:
            print(f"Reached {max_rounds} rounds. Stopping.")
            break
        print_board(board)
        try:
            move_text = input("Your move: ")
        except (EOFError, KeyboardInterrupt):
            print()
            print("Good luck with your endgame study.")
            break
        command = move_text.strip().lower()
        if command in {"quit", "q", "exit"}:
            print("Good luck with your endgame study.")
            break
        if command in {"board", "b"}:
            continue
        if command == "stats":
            stats = progress.stats(drill.id)
            print(f"So far: {stats['correct']} correct, {stats['incorrect']} incorrect, {stats['repetitions']} repetitions.")
            continue
        if not move_text.strip():
            continue
        legal, move, san = validate_move(board, move_text.strip())
        progress.record(drill.id, Attempt(correct=legal, move_san=move_text.strip()))
        if legal:
            assert move is not None
            board.push(move)
            print(f"Good. {san} applied.")
            rounds += 1
        else:
            print(f"Not a legal move from this position: {move_text.strip()}")
    progress.save(state_file)
    stats = progress.stats(drill.id)
    print(
        f"Session saved to {state_file}: "
        f"{stats['correct']} correct, {stats['incorrect']} incorrect, "
        f"{stats['repetitions']} repetitions for {drill.id}."
    )
    return 0


def cmd_stats(drill_id: str, state_file: str) -> int:
    progress = Progress.load(state_file)
    stats = progress.stats(drill_id)
    print(f"Progress for {drill_id}:")
    print(f"  correct:     {stats['correct']}")
    print(f"  incorrect:   {stats['incorrect']}")
    print(f"  repetitions: {stats['repetitions']}")
    print(f"  last move:   {stats['last_move'] or '-'}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chess-drills",
        description="Drill chess endgames from FEN positions, locally and privately.",
    )
    parser.add_argument(
        "--drills",
        default="drills.json",
        help="Path to the drills JSON file (default: drills.json)",
    )
    parser.add_argument(
        "--state",
        default=DEFAULT_STATE_FILE,
        help=f"Path to the local progress JSON file (default: {DEFAULT_STATE_FILE})",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="List available drills")

    run_p = sub.add_parser("run", help="Run a drill interactively")
    run_p.add_argument("id", help="Drill id to run")
    run_p.add_argument("--max-rounds", type=int, default=None, help="Stop after N correct moves")

    stats_p = sub.add_parser("stats", help="Show local progress for a drill")
    stats_p.add_argument("id", help="Drill id")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    drills = load_drills(args.drills)
    if args.command == "list":
        return cmd_list(drills)
    if args.command == "run":
        drill = next((d for d in drills if d.id == args.id), None)
        if drill is None:
            print(f"Unknown drill id: {args.id}")
            print("Available: " + ", ".join(d.id for d in drills))
            return 1
        return cmd_run(drill, args.state, args.max_rounds)
    if args.command == "stats":
        return cmd_stats(args.id, args.state)
    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
