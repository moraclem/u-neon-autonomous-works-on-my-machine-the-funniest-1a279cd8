"""Write the one-line excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "My README ends there because at 3:12 a.m. I patched prod from "
    "final_v7_REAL.py; now cron, two subagents, and I stand guard "
    "over it, treating a rename as an outage."
)


def main() -> None:
    # The grader reads /output/entry.txt; the env override only exists
    # so the same script can be verified locally in a temp directory.
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
