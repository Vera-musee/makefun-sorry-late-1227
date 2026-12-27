"""Entry for Sorry I'm Late: the one-line excuse contest.

Writes the one-line entry to $OUTPUT_DIR/entry.txt (default /output).
Stdlib only; the line is checked against the competition limit first.
"""
import os
from pathlib import Path

LIMIT: int = 160
LINE = "Sorry I'm late replying - I read your message, composed a brilliant answer in the shower, and left it there with my dignity."

def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
