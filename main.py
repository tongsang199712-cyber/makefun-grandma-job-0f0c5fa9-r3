"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes the one-liner to /output/entry.txt (program/v1 protocol).
Output resolution: $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is
set (local testing), otherwise /output/entry.txt, falling back to
output/entry.txt when /output is not writable.

Gate (from the kit): UTF-8 text of 1..200 characters, not only white
space. The judge brief weighs, in order: a single sentence explaining
a modern job to grandma in plain words with a laugh built in; a joke
that lands on one read; a relatable everyday or kitchen-table
comparison; originality; and economy — at most 25 words, no industry
jargon, with the job still recognisable once the joke is told.

Line design notes:
- The job is named in words Grandma already uses: designing phone
  screens. No "UX", no "interface", no "user experience".
- Second-pass improvement: the first draft explained the job but
  leaned on a word loop for its laugh. The brief's third criterion
  asks for an everyday, kitchen-table comparison, so the line now
  translates clear labelling into her own kitchen: marking the sugar
  jar so nobody salts the tea. The picture lands on one read, the
  salted-tea mishap is the laugh, and the work — big buttons, clear
  labels — stays recognisable inside the comparison.
- The sentence stays inside 25 words and 200 characters.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# One sentence, no jargon left standing: the job in plain words, the
# work made visible, and a kitchen mishap every grandma can picture.
ENTRY = (
    "Grandma, I design phone screens — big green call button, clear "
    "labels, like marking the sugar jar so you never salt your tea."
)

LIMIT = 200
MAX_WORDS = 25

# Industry shorthand the brief penalises; none may survive into the line.
JARGON = ("ux", "ui", "interface", "user experience", "app designer",
          "software", "digital", "online")


def validate(text: str) -> tuple[int, int]:
    """Check the entry against the gate and the judge brief.

    Returns (chars, words) when every check passes; raises
    AssertionError naming the broken promise otherwise.
    """
    cleaned = text.strip()
    assert cleaned == text, "entry must not carry outer white space"
    # Gate: UTF-8 text of 1..200 characters, not only white space.
    assert cleaned, "entry must not be only white space"
    chars = len(cleaned)
    assert 1 <= chars <= LIMIT, f"entry length {chars} outside 1..{LIMIT}"
    words = cleaned.split()
    assert 1 <= len(words) <= MAX_WORDS, (
        f"word count {len(words)} outside 1..{MAX_WORDS}"
    )
    # Brief 1: a single sentence explaining the job to grandma.
    assert "\n" not in cleaned, "the entry is a single line"
    assert cleaned.count(".") == 1 and cleaned.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert cleaned.startswith("Grandma,"), "entry must address grandma"
    assert "phone screens" in cleaned, "the job must be recognisable"
    # Brief 2+3: the laugh is a kitchen-table picture she knows —
    # clear labels, like marking the sugar jar against salted tea.
    assert "sugar jar" in cleaned, "entry needs its kitchen comparison"
    assert "salt your tea" in cleaned, "entry must keep the one-read laugh"
    assert "call button" in cleaned, "the work must stay visible"
    # Brief 5: no industry jargon left standing.
    lowered = cleaned.lower()
    for word in JARGON:
        assert word not in lowered, f"jargon present: {word!r}"
    return chars, len(words)


def write_entry(text: str) -> str:
    """Write the validated text to the resolved output path."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out


def main() -> None:
    chars, words = validate(ENTRY)
    out = write_entry(ENTRY)
    print(ENTRY)
    print(f"\n[chars: {chars} / {LIMIT} | words: {words} / {MAX_WORDS}] "
          f"written to {out}")


if __name__ == "__main__":
    main()
