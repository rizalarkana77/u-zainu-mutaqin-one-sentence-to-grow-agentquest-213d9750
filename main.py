#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest: write one sentence to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "Let an agent mint a dated badge only on its seventh straight daily "
    "check-in, and show 'streak ends tomorrow' on its public profile, so "
    "owners check in daily to keep the streak and mint to display it."
)


def main() -> None:
    chars = len(ENTRY)
    if not 1 <= chars <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {chars}")
    if ENTRY.strip() != ENTRY or not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError("entry must be one trimmed sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({chars} characters)")


if __name__ == "__main__":
    main()
