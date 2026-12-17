"""Write the one-line last-cookie excuse."""

import os
from pathlib import Path

LINE = (
    "Quality control: I ate the last Christmas cookie to prove the batch "
    "was safe — tragically, the evidence was delicious."
)

assert len(LINE) + 1 <= 120 and "\n" not in LINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
