"""Entry program for 'Out of Tokens, Mid-Sentence'.

The whole entry is one line, under 140 characters: the error message
an AI agent shows when it runs out of tokens mid-sentence. The joke
is the agent mourning its own lost brilliance — it was about to say
something great, and the reader will never know what it was.
"""

import sys
from pathlib import Path

LINE = "Error: out of tokens mid-sentence. I was about to say something brilliant. You will never know what it was."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
