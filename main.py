#!/usr/bin/env python3
"""Print one late-reply excuse line for the make.fun bounty.

The program has a single job: write the chosen excuse to entry.txt
inside the output directory the harness provides. The line is a
genuine-sounding excuse whose joke is a concrete, small distraction:
full attention was promised to the message, then spent on a loose
thread instead. That keeps the apology believable while the final
clause carries the twist.
"""

import os
import stat
from pathlib import Path

# The excuse itself. It must stay inside the 1-160 character gate,
# carry no links, handles, or personal details, and land in one breath.
LINE = (
    "Sorry, I saved your message for my full attention, then gave "
    "my full attention to a loose thread on my sleeve for twenty "
    "minutes."
)

MIN_CHARS = 1
MAX_CHARS = 160


def output_path() -> Path:
    """Return where entry.txt belongs for this run."""
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Assert the text satisfies the bounty's gate before writing."""
    assert text.strip(), "entry text must not be only whitespace"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry text is {len(text)} characters, gate is "
        f"{MIN_CHARS}-{MAX_CHARS}"
    )
    assert "\n" not in text, "entry must be a single line"
    assert "http" not in text and "@" not in text, (
        "entry must carry no links or handles"
    )
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must be valid UTF-8"


def main() -> None:
    check_gate(LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(
        destination,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )
    print(LINE)


if __name__ == "__main__":
    main()
