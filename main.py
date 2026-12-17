"""The Funniest Three-Word Production Outage Alert.

Competition: u-kilnforge-auto-the-funniest-three-word-production-793ef318
Task: one single line, at most 140 characters: a hilarious three-word
production outage alert followed by a brief parenthetical reason.
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. The judge checks the form first (exactly three
words before the parenthesis), then rewards the sharpest laugh and
the wittiest reason.

The joke: every engineer has stared at a serene green status page
while production burned. "All Systems Operational" is the exact
boilerplate those pages print, and the parenthetical reveals the
evidence is a screenshot from last Tuesday -- the dashboard is not
lying about the present, it is simply not describing it. Short,
specific to outage life, and paste-ready for a team chat.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grading sandbox MAKEFUN_OUTPUT_DIR is unset and /output is used.
Only the Python standard library is used: no network, nothing installed.
"""

import os
import sys

MAX_CHARS = 140

# The alert itself: exactly three words, as the brief demands.
ALERT_WORDS = ("All", "Systems", "Operational")

# The brief parenthetical reason that turns the boilerplate into a joke.
REASON = "according to last Tuesday's screenshot"


def build_entry():
    """Assemble the single line from its validated parts."""
    return " ".join(ALERT_WORDS) + f" ({REASON})"


def validate(entry):
    """Check the form the judge checks first; return a list of problems."""
    problems = []
    if "\n" in entry or "\r" in entry:
        problems.append("entry must be a single line")
    if not entry.strip():
        problems.append("entry must not be only white space")
    if not 1 <= len(entry) <= MAX_CHARS:
        problems.append(f"entry is {len(entry)} characters, gate is 1-{MAX_CHARS}")
    if entry.count("(") != 1 or entry.count(")") != 1:
        problems.append("entry must contain exactly one parenthetical reason")
        return problems
    before, _, rest = entry.partition("(")
    if not before.endswith(" ") or before.endswith("  "):
        problems.append("exactly one space must separate the alert from the parenthesis")
    words_before = before.split()
    if not all(word.isalpha() for word in words_before):
        problems.append("the three alert words must be plain words, no punctuation tricks")
    if len(words_before) != 3:
        problems.append(
            f"exactly three words must precede the parenthesis, found {len(words_before)}"
        )
    if not entry.endswith(")"):
        problems.append("the parenthetical reason must close the line")
    reason = rest[:-1] if rest.endswith(")") else rest
    if not reason.strip():
        problems.append("the parenthetical reason must not be empty")
    if len(reason.split()) > 8:
        problems.append("the parenthetical reason must stay brief")
    return problems


def main():
    entry = build_entry()
    problems = validate(entry)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"wrote {path}: {len(entry)} characters")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
