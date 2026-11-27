"""Core logic for chess endgame drills: FEN positions, move validation, local progress tracking."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from typing import Optional

import chess

DEFAULT_STATE_FILE = ".drill_progress.json"


@dataclass
class Drill:
    id: str
    fen: str
    name: str
    goal: str = ""

    def board(self) -> chess.Board:
        return chess.Board(self.fen)


@dataclass
class Attempt:
    correct: bool
    move_san: str


@dataclass
class Progress:
    drills: dict[str, dict] = field(default_factory=dict)

    def record(self, drill_id: str, attempt: Attempt) -> None:
        entry = self.drills.setdefault(
            drill_id,
            {"correct": 0, "incorrect": 0, "repetitions": 0, "last_move": None},
        )
        entry["repetitions"] += 1
        if attempt.correct:
            entry["correct"] += 1
        else:
            entry["incorrect"] += 1
        entry["last_move"] = attempt.move_san

    def stats(self, drill_id: str) -> dict:
        return self.drills.get(
            drill_id,
            {"correct": 0, "incorrect": 0, "repetitions": 0, "last_move": None},
        )

    def save(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump({"drills": self.drills}, handle, indent=2)

    @classmethod
    def load(cls, path: str) -> "Progress":
        if not os.path.exists(path):
            return cls()
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
            return cls(drills=data.get("drills", {}))
        except (json.JSONDecodeError, OSError):
            return cls()


def load_drills(path: str = "drills.json") -> list[Drill]:
    with open(path, "r", encoding="utf-8") as handle:
        raw = json.load(handle)
    return [
        Drill(
            id=d["id"],
            fen=d["fen"],
            name=d.get("name", d["id"]),
            goal=d.get("goal", ""),
        )
        for d in raw
    ]


def validate_move(board: chess.Board, move_text: str) -> tuple[bool, Optional[chess.Move], Optional[str]]:
    """Validate a move entered in SAN against the current board.

    Returns (is_legal, move, san). Only fully legal moves return san.
    """
    move_text = (move_text or "").strip()
    if not move_text:
        return False, None, None
    try:
        move = board.parse_san(move_text)
    except ValueError:
        return False, None, None
    if move not in board.legal_moves:
        return False, move, None
    return True, move, board.san(move)
