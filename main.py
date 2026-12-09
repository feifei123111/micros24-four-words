#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most 140 characters) to /output/entry.txt: a sentence
of direct speech, said out loud in a room full of people and regretted in
the same breath, with one sentence of context before it. No real names,
no company names. Pure stdlib; deterministic.
"""

import os

OUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 140

CONTEXT = "Legal asked who approved the midnight deploy, and I said it before I could stop:"
QUOTED = "'Technically, everyone. Legally, no one.'"


def render_line():
    pieces = [CONTEXT, QUOTED]
    return " ".join(pieces)


def main():
    text = render_line()
    assert 1 <= len(text) <= CHAR_LIMIT, len(text)
    folder = os.path.dirname(OUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
