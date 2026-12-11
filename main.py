#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one line (<=199 chars) to /output/entry.txt: the
brutally honest 'Restart Required to Install Updates' popup
that interrupts you mid-work.
"""
import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs and the "
    "report due in 10 minutes will still be here after the restart. They "
    "won't \u2014 'Remind me later' just reschedules it for mid-sentence."
)

def main() -> None:
    if len(LINE) > 199 or not LINE.strip():
        raise SystemExit(f"entry must be 1-199 non-blank chars, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
