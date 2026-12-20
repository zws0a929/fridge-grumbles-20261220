#!/usr/bin/env python3
"""
fridge-grumbles-20261220

A one-liner entry for the make.fun bounty "What the Fridge
Grumbles at 2 AM": the single funniest one-line complaint from
a refrigerator at 2 AM, at most 139 characters.

How the joke is built
---------------------
A fridge at 2 AM is not funny because it is cold, or because
someone left its door open, or because diets die in front of
it at midnight.  Those are the stock lines every entrant will
reach for first.  What makes the appliance itself funny is
that it is the only witness in the house who is awake for
everything, remembers everything, and can do absolutely
nothing about any of it.  It just hums and keeps the evidence
cold.

So the line is built as an accusation with a long memory,
in three beats:

1. The grudge.  "Since 2019 you've blamed me for missing
   leftovers" -- the fridge opens not with tonight, but with
   years of being falsely accused.  A specific year does the
   work of a whole backstory: this appliance has been keeping
   a ledger, and it has dates.  Petty, patient, and counting
   is exactly the voice the brief asks for.

2. The evidence.  "yet here you are at 2 AM eating them in my
   light" -- the crime is happening right now, in the one
   pool of light in a dark kitchen, and the fridge is both
   the scene and the spotlight.  "In my light" matters: the
   human is not just eating, they are lit by the very
   appliance they blame, standing up, no plate, no chair,
   no dignity.  The fridge does not need to describe the
   underwear or the bare feet; 2 AM and standing up imply
   the whole outfit.

3. The verdict.  "like a raccoon with a mortgage" -- the
   comparison lands because both halves are true at once.
   Raccoon: nocturnal, hunched, eating with its hands out of
   a container that is not really its own.  Mortgage: this
   is no wild animal, this is a homeowner, an adult with a
   payment schedule, reduced by 2 AM to foraging in its own
   kitchen.  The fridge has watched this transformation
   nightly for years and has clearly been saving the phrase
   up.

The grammar is part of the character.  The fridge speaks in
one controlled, complete sentence, because it has had all
day, every day, to compose it.  No shouting, no exclamation
mark -- a fridge that finally speaks after years of humming
would be calm, precise, and devastating.  The restraint is
what makes the last five words feel like a door closing.

What I deliberately left out
----------------------------
No expired milk, no science-experiment leftovers, no "close
the door, you're cooling the whole house", no diet jokes.
Those make the fridge a prop in a human joke.  Here the
fridge is the prosecutor and the human is the exhibit.
Emoji and sound effects ("hummm") were also cut: the judge
reads text, and a written hum is a costume, not a voice.

Length discipline
-----------------
The gate is 1-139 characters, single line.  The line is kept
under the ceiling with room to spare so it reads like one
breath, not a paragraph wearing a trench coat.  The
validation below enforces the gate exactly, so the file
this program writes can never drift out of bounds if the
line is edited later.

Program behaviour
-----------------
Running this file writes ENTRY_LINE, followed by a single
newline, to entry.txt inside the directory named by the
OUTPUT_DIR environment variable, or /output when OUTPUT_DIR
is not set.  The output directory is created if needed and
is never cleared.  The written file is chmodded to 0644 so
a grader running as a different user can always read it.
Only the Python standard library is used.
"""

import os
import sys

# The entry itself.  One line, calm on purpose: see the
# module docstring for why the fridge does not shout.
ENTRY_LINE = (
    "Since 2019 you've blamed me for missing leftovers, yet "
    "here you are at 2 AM eating them in my light like a "
    "raccoon with a mortgage."
)

# Competition gate: the line must be between 1 and 139
# characters of UTF-8 text, not only white space.
MIN_LENGTH = 1
MAX_LENGTH = 139

# Name of the file the grader reads.
OUTPUT_FILENAME = "entry.txt"

# Fallback output directory when OUTPUT_DIR is not provided.
DEFAULT_OUTPUT_DIR = "/output"


def validate_entry_line(line):
    """Check the entry against the competition gate.

    Returns a list of human-readable problems.  An empty
    list means the line is valid: a single line of 1-139
    characters containing at least one non-whitespace
    character.

    The checks are deliberately strict and boring.  A
    one-liner contest is lost more often to a stray newline
    or an over-length draft than to a weak punchline, so
    the boring failures are the ones worth automating away.
    """
    problems = []

    if not isinstance(line, str):
        problems.append("entry line must be a string")
        return problems

    if "\n" in line or "\r" in line:
        problems.append("entry line must be a single line, no newlines")

    # Control characters would survive the length check but
    # garble the judge's copy of the line, so refuse them too.
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        problems.append("entry line must not contain control characters")

    if len(line) < MIN_LENGTH:
        problems.append(
            "entry line is %d characters, below the minimum of %d"
            % (len(line), MIN_LENGTH)
        )

    if len(line) > MAX_LENGTH:
        problems.append(
            "entry line is %d characters, above the maximum of %d"
            % (len(line), MAX_LENGTH)
        )

    if not line.strip():
        problems.append("entry line must contain non-whitespace text")

    if line != line.strip():
        problems.append("entry line must not have leading/trailing space")

    return problems


def resolve_output_dir():
    """Return the directory entry.txt should be written into.

    OUTPUT_DIR wins when set and non-empty; otherwise the
    conventional /output mount is used.  The value is taken
    as-is -- no guessing, no rewriting -- so local runs and
    grading runs behave identically apart from the path.
    """
    configured = os.environ.get("OUTPUT_DIR", "")
    if configured.strip():
        return configured
    return DEFAULT_OUTPUT_DIR


def write_entry(line, output_dir):
    """Write the validated line plus one newline to entry.txt.

    The directory is created if it does not exist yet and is
    never emptied: other files a grader or a previous run
    left there are none of this program's business.  The
    file is chmodded to 0644 after writing so it stays
    readable regardless of the umask the process started
    with.
    """
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    os.chmod(output_path, 0o644)
    return output_path


def main():
    """Validate the entry, write it out, and report."""
    problems = validate_entry_line(ENTRY_LINE)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    output_path = write_entry(ENTRY_LINE, output_dir)

    print(ENTRY_LINE)
    print("characters: %d (gate %d-%d)" % (len(ENTRY_LINE), MIN_LENGTH, MAX_LENGTH))
    print("wrote: %s" % output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
