"""Entry for Famous Last Words Before Prod Breaks.

The joke is a stack of small, familiar decisions, each defensible alone
and fatal together: the change is tiny, the day is Friday, the clock
says 4:59 p.m., and neither tests nor a rollback plan made the cut.
What sells it is the confidence at the end, right before production
collects the bill.
"""

import os

# Two halves, joined once, so the exact wording stays easy to audit:
# the quote itself, then the scene that makes it a famous last word.
PARTS = (
    "'It's just a one-line config change,' I said,",
    "deploying Friday at 4:59 p.m.—no tests, no rollback, full confidence.",
)
MAX_CHARS = 140


def build_line():
    """Join the quote and its scene into the single entry line."""
    return " ".join(PARTS)


def output_path():
    """Where entry.txt belongs, honouring the harness variables."""
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return os.path.join(folder, "entry.txt")


def main():
    line = build_line()
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    if not line.strip() or "\n" in line or len(line) > MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
