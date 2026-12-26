#!/usr/bin/env python3
"""Write the typing-dots one-liner to /output/entry.txt.

The competition asks for one line of at most 140
characters: the funniest thought while watching someone
type a reply and then stop, with one believable personal
detail. Eight candidates were drafted (see
CANDIDATES.md); the winner counts four minutes of typing
dots that collapse somewhere between "sure" and a
paragraph, because the writer's sister chose violence and
went to boil the kettle instead — the kettle, not the
tea, because boiling it is the moment she fully leaves
the conversation. The line runs 139 characters, inside
the 140 cap with one to spare.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory
for local tests; by default the entry is written to
/output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "Four minutes of typing dots, then nothing — somewhere "
    "between 'sure' and a paragraph, my sister chose "
    "violence and went to boil the kettle."
)


def main() -> None:
    assert TEXT.strip(), "entry must not be only white space"
    assert 1 <= len(TEXT) <= 140, f"length {len(TEXT)} outside 1-140"
    assert "typing dots" in TEXT, "the line must name the dots"
    assert "kettle" in TEXT, "the personal detail must stay"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(TEXT)} chars to {entry_path}")


if __name__ == "__main__":
    main()
