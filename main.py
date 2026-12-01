"""Standup Alibi Sprint — make.fun entry.

The program writes a single-sentence excuse for missing the morning
standup to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Deterministic: no network, no randomness, no clock.
"""

import os

# The entry: one line, 178 characters (limit 180), plain text.
ENTRY_TEXT = "Sorry I missed standup \u2014 my alarm joined a meeting about meetings, my laptop updated itself into a new personality, and by the time I escaped, the sprint had moved on without me."

# Gate from the competition rules: /output/entry.txt must be 1-180 chars.
ENTRY_LIMIT = 180


def build_output_path(out_dir: str) -> str:
    """Return the path of the output file inside ``out_dir``."""
    return os.path.join(out_dir, "entry.txt")


def emit(text: str, path: str) -> None:
    """Write ``text`` to ``path`` and make it world-readable."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= ENTRY_LIMIT, "entry fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    emit(ENTRY_TEXT, build_output_path(out_dir))
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
