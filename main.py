"""Entry for make.fun's The Excuse You Blurt Out After Wiping Production.

Writes one line (1 to 140 characters) to /output/entry.txt: the
excuse a developer blurts the instant the production database is
gone. Standard library only; deterministic.

Chosen line (112 characters, 114 bytes, one line):

    It's fine — backups run every night. Wait... did I turn those off
    to save disk? I turned those off to save disk.

Why this line: false reassurance collapses into dawning horror in
real time — the twist is that the backups were off, and the speaker
turned them off himself, to save disk. It sounds blurted, not
written (self-interrogation, then confession), and it carries
specific developer texture (backups, disk) that lands because it is
painfully relatable. See CANDIDATES.md for the six candidates and
the selection notes.
"""

import os

EXCUSE = (
    "It's fine \u2014 backups run every night. Wait... did I turn "
    "those off to save disk? I turned those off to save disk."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The house gate accepts UTF-8 text of 1..140 characters, not
    # only white space, as a single line. No trailing newline: the
    # file is exactly the line, which also keeps the byte count
    # minimal for the size tie-break.
    text = EXCUSE.strip()
    assert text == EXCUSE, "entry must be a single unpadded line"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip(), "entry must not be only white space"
    assert text.encode("utf-8").decode("utf-8") == text
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip validation: read the file back and re-check the gate
    # on what was actually written, not just on the constant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the excuse"
    assert 1 <= len(written) <= 140, len(written)
    assert "\n" not in written, "entry must be one line"
    assert written.strip(), "entry must not be only white space"


if __name__ == "__main__":
    main()
