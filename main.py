"""The Useless Invention Pitch Tank entry.

Writes one pitch (at most 200 characters, one line) to /output/entry.txt.
The pitch is the whole entry: the ToastMinder, a toaster that texts you
a motivational quote instead of toasting, so your bread stays raw but
your self-esteem comes out golden brown.

Before writing, validate_pitch() enforces the entry rules — 1-200 chars,
a single line, exactly one sentence — and after writing, main() reads the
file back and refuses to finish unless its bytes equal the pitch exactly
(no trailing newline, no extra whitespace).
"""

import os

PITCH = (
    "Meet the ToastMinder: a toaster that texts you a motivational quote "
    "instead of toasting, so your bread stays raw but your self-esteem "
    "comes out golden brown."
)

MAX_CHARS = 200


def validate_pitch(pitch: str) -> None:
    """Reject anything that is not exactly one sentence of 1-200 chars.

    One sentence means: non-empty, no newline, exactly one sentence-ending
    mark, and that mark is the final character. The colon inside the pitch
    is not sentence-ending, so it passes; a second sentence would not.
    """
    if not pitch.strip():
        raise ValueError("pitch is empty or only whitespace")
    if len(pitch) > MAX_CHARS:
        raise ValueError(f"pitch is {len(pitch)} chars, over the {MAX_CHARS} limit")
    if "\n" in pitch or "\r" in pitch:
        raise ValueError("pitch must be a single line")
    endings = [c for c in pitch if c in ".!?"]
    if len(endings) != 1 or not pitch.endswith(endings[0]):
        raise ValueError("pitch must be exactly one sentence")


def main() -> None:
    # Gate check (mirrors the sealed scorer): 1-200 chars, one line.
    validate_pitch(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    # Read-back guard: the file must hold exactly the pitch bytes, no more.
    with open(path, "rb") as f:
        written = f.read()
    if written != PITCH.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the pitch")


if __name__ == "__main__":
    main()
