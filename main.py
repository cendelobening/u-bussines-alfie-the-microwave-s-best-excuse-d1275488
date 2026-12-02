#!/usr/bin/env python3
"""The Microwave's Best Excuse.

The line is a deadpan excuse in the microwave's own voice: it did the
one job everyone can see (spinning the plate) and calmly disowns the
one job everyone actually wanted (heating the food), blaming a job
description it never signed. One sentence, one specific detail
(forty-five turns, the count of a full short cycle, so the excuse
sounds witnessed rather than vague), an em-dash pivot instead of a
second sentence so no extra clause does the work for it.
"""

import os
import stat

ENTRY = "I spun the plate forty-five times like a professional \u2014 heating it was never in my job description."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate self-check: 1-280 chars, a single line, not only whitespace.
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert text.count(".") <= 1, "entry must be a single sentence"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" keeps the write byte-exact on every platform.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"output file mode is {oct(mode)}, expected 0o644"

    # Read it back and verify the file holds exactly the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "written file does not match entry"
    assert len(written.encode("utf-8")) == os.path.getsize(OUTPUT_PATH), \
        "file byte size does not match entry encoding"
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
