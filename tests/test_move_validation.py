"""Tests for move validation in chess endgame drills."""

import chess

from chess_endgame_drills.drills import Attempt, Drill, Progress, validate_move


def test_legal_king_move_is_valid():
    board = chess.Board("8/8/8/8/8/4K3/4p3/4k3 w - - 0 1")
    legal, move, san = validate_move(board, "Kd4")
    assert legal is True
    assert move is not None
    assert san == "Kd4"


def test_illegal_king_move_is_rejected():
    board = chess.Board("8/8/8/8/8/4K3/4p3/4k3 w - - 0 1")
    legal, move, san = validate_move(board, "Ke5")
    assert legal is False
    assert move is None
    assert san is None


def test_bad_syntax_is_rejected():
    board = chess.Board("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")
    legal, move, san = validate_move(board, "z9")
    assert legal is False
    assert san is None


def test_empty_input_is_rejected():
    board = chess.Board()
    legal, _, _ = validate_move(board, "")
    assert legal is False


def test_castling_when_path_is_clear():
    board = chess.Board("r3k2r/8/8/8/8/8/8/R3K2R w KQkq - 0 1")
    legal, move, san = validate_move(board, "O-O")
    assert legal is True
    assert san == "O-O"


def test_move_giving_check_validates():
    board = chess.Board("4k2r/8/8/8/8/8/8/R5K1 w - - 0 1")
    legal, _, san = validate_move(board, "Re1+")
    assert legal is True
    assert "+" in san


def test_every_legal_move_validates():
    board = chess.Board("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")
    for move in board.legal_moves:
        san = board.san(move)
        legal, _, _ = validate_move(board, san)
        assert legal is True, f"{san} should be legal"


def test_drill_board_matches_fen():
    drill = Drill(id="kpk", fen="8/8/8/8/8/4K3/4p3/4k3 w - - 0 1", name="King and pawn vs king")
    assert drill.board().turn is chess.WHITE
    assert drill.board().piece_at(chess.E2).symbol() == "p"


def test_progress_records_correct_and_incorrect_attempts():
    progress = Progress()
    progress.record("kpk", Attempt(correct=True, move_san="Kd4"))
    progress.record("kpk", Attempt(correct=False, move_san="Ke5"))
    stats = progress.stats("kpk")
    assert stats["correct"] == 1
    assert stats["incorrect"] == 1
    assert stats["repetitions"] == 2


def test_progress_unknown_drill_returns_zeros():
    progress = Progress()
    assert progress.stats("nope")["repetitions"] == 0
