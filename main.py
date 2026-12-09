"""Famous Last Words Before Prod Breaks entry.

Candidates considered:
1. One-line config change, Friday 4:59 p.m., no tests, no rollback.
2. Works on my machine; prod promoted his laptop to the internet.
3. One tiny hotfix that taught the status page to scream.
4. Editing prod directly because staging has worse lighting.
5. Reversible migration that turned out to be a one-way door.

Candidate 1 won: every engineer has said it, and the stacked specifics
(Friday, 4:59, no tests, no rollback) make the doom feel scheduled.
"""

import os
from pathlib import Path

QUOTE = "'It's just a one-line config change,' I said,"
SCENE = "deploying Friday at 4:59 p.m.—no tests, no rollback, full confidence."
LINE = f"{QUOTE} {SCENE}"


def pick_output_dir() -> Path:
    return Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    # Gate assumed from the brief: one joke, at most 140 characters.
    # Coordinator must re-check /requirements + /quota after opening.
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, gate is 140")
    folder = pick_output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
