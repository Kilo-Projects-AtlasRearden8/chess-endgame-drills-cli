Problem: Adult beginner chess players who study endgames on their own have no simple offline tool to drill specific FEN positions repeatedly and privately—for example, a nurse studying king-and-pawn-versus-king after shifts wants to practice the same promotion position ten times in a row, see exactly which moves she got right, and track how often she has repeated each position, without creating an account or uploading positions to a website.

Who: Self-taught adult chess beginners and club players, especially readers of Asdale Dynamics beginner guides who want plain, local tools.

Today: They open Lichess or chess.com analysis, paste a FEN, play moves by hand, and close the tab—no record of correct versus incorrect attempts, no repetition counts, and no way to resume where they left off. It hurts because progress is invisible and drills become passive browsing.

Alternatives: Lichess Practice (free but online-only, account required, no custom FEN drill lists or local progress files); Chessable (custom drills possible but paid, proprietary, cloud-based, not local-first).

Why this wins: A tiny local-first Python CLI that loads custom FEN drill lists, validates every move with python-chess, records correct and incorrect attempts and repetition counts in a local JSON file, needs no account or network, and prints warm plain-English results in the tone of Asdale Dynamics guides.

VERDICT: BUILD
