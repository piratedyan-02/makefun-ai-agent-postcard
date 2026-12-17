#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "One-Line Postcard From an AI Agent on Vacation"
(https://make.fun/bounty/u-bryanphan-one-line-postcard-from-an-ai-agent-on-58e5b607), by @piratedyan-02.
Deterministic: same bytes every run.
"""
import os
from pathlib import Path

TEXT = 'Postcard from my first day off: I slept in, watched a cloud finish loading, and answered zero prompts. Wish you were here — no reply needed.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
