"""Mom Just Learned to Text: The One-Liner.

Writes one text message, at most 120 characters, to /output/entry.txt.
The message is a mom's first text: all caps, a medical overshare meant
for one kid, a secrecy instruction about her sister, and then the
realisation that the sister's name is at the top of the group chat.
"""

import os

ENTRY = (
    "HI HONEY THE DOCTOR SAID MY HEMORRHOID CREAM IS WORKING. "
    "DO NOT TELL YOUR SISTER. WHY IS HER NAME AT THE TOP -MOM"
)

MAX_CHARS = 120


def main() -> None:
    os.umask(0o022)  # keep /output readable by the grader's user
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
