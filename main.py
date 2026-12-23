"""Not on the list: one fixed excuse line, written deterministically.

The line is the whole entry. A cat sitting on both warm shoes is
already a hostage scene; the joke turns her stare into a bouncer
checking the 9 a.m. meeting list and not finding the owner's name,
so the lateness is not laziness, it is denied entry by the only
staff member who never blinks. One breath, punchline last, and no
explanation after it to soften the refusal.

This module checks the line against the competition gate (UTF-8
text, 1 to 159 characters, a single line with no edge whitespace),
writes it to entry.txt in the output folder, and reads it back to
prove the bytes on disk are exactly the bytes intended. Running it
twice changes nothing. Pure standard library, no network.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my cat is sitting on both warm shoes, "
    "staring like a bouncer who checked the 9 a.m. meeting list "
    "and didn't find my name."
)

MIN_CHARS = 1
MAX_CHARS = 159  # gate is under 160; the line itself is 138 characters
ENTRY_NAME = "entry.txt"
ENTRY_MODE = 0o644


def validate(text):
    """Return text unchanged when it passes the one-line gate."""
    if not isinstance(text, str):
        raise TypeError("entry line must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry line length outside 1..159 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry line must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must stay on one line")
    text.encode("utf-8")
    return text


def output_folder():
    """Folder the harness reads: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    data = validate(LINE).encode("utf-8")
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, ENTRY_NAME)
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(path, ENTRY_MODE)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise RuntimeError("entry.txt read-back mismatch")
    print(f"wrote {ENTRY_NAME}: {len(LINE)} characters, {len(data)} bytes")


if __name__ == "__main__":
    main()
