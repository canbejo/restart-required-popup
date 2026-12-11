"""Deterministic single-line entry for the make.fun Restart Required popup bounty (writes UTF-8 entry.txt to MAKEFUN_OUTPUT_DIR or /output)."""

import os
from pathlib import Path

POPUP_LINE = (
    "Restart required to install updates: we slipped this popup under your cursor "
    'as you clicked Save on Final_Deck_v6.pptx. Thanks for choosing "Restart Now."'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(POPUP_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
