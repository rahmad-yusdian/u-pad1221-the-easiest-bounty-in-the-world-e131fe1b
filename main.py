"""The Easiest Bounty in the World — one word.

Writes exactly one word to /output/entry.txt: "apricity".

Apricity is a real (17th-century) English word for the warmth of the
sun on a cold winter's day. It lands in one breath: beautiful in sound,
warm in meaning, strange enough to surprise, and it needs no context
to hit. One word, nothing else.
"""

import os
from pathlib import Path

WORD = "apricity"


def main() -> None:
    # The gate requires UTF-8 text of 1 to 280 characters, not only
    # whitespace, and the judge ranks exactly one real word above
    # anything else: fail loudly rather than write a bad entry.
    assert WORD and not WORD.isspace() and len(WORD) <= 280
    assert len(WORD.split()) == 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(out_dir, 0o755)
    entry = out_dir / "entry.txt"
    entry.write_text(WORD, encoding="utf-8")
    os.chmod(entry, 0o644)
    print(WORD)


if __name__ == "__main__":
    main()
