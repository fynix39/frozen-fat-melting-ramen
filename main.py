#!/usr/bin/env python3
"""Frozen Fat, Melting — one-line ramen recipe entry.

Writes exactly one sentence (197 characters) to entry.txt in the output
directory: MAKEFUN_OUTPUT_DIR when set, else /output, which is where the
grader looks. Standard library only, no network, no randomness, no input
files, so every run produces identical bytes.
"""

import os
import sys

# The recipe, in the order a cook works: a two-source broth built over
# 8 hours, strained over named seasoning (shoyu-mirin tare) and black
# garlic oil, noodles with an exact 90-second boil, three named toppings,
# and the trick — frozen chicken fat that melts into the bowl as you eat,
# enriching the broth gradually instead of all at once.
RECIPE = (
    "Simmer pork bones and chicken wings 8 hours, strain over "
    "shoyu-mirin tare and black garlic oil, add noodles boiled "
    "90 seconds, chashu, ajitama, scallions, and frozen chicken "
    "fat melting as you eat."
)

MAX_CHARS = 200

# The parts the brief asks one line to carry, in cooking order: how the
# broth is built and for how long, what seasons it, the noodles and their
# exact timing, what goes on top, and the one memorable trick. If a future
# edit drops any of them, the program refuses to write rather than quietly
# entering a weaker bowl.
REQUIRED_PHRASES = (
    "pork bones and chicken wings 8 hours",  # broth, built, timed
    "shoyu-mirin tare",                      # seasoning
    "black garlic oil",                      # aroma oil
    "noodles boiled 90 seconds",             # noodles, timed
    "chashu, ajitama, scallions",            # toppings
    "frozen chicken fat melting as you eat",  # the trick
)


def validate(text):
    """Refuse anything the gate would refuse, before writing a byte."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("recipe must be 1-%d characters, got %d"
                         % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("recipe must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("recipe must be one line")
    # One sentence: a single full stop, at the very end, and no other
    # sentence terminator hiding earlier in the line.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("recipe must be exactly one sentence")
    if "!" in text or "?" in text:
        raise ValueError("recipe must be exactly one sentence")
    for phrase in REQUIRED_PHRASES:
        if phrase not in text:
            raise ValueError("recipe is missing %r" % phrase)


def output_dir(argv):
    # A directory argument wins for local tests; the grader passes none,
    # so it falls through to MAKEFUN_OUTPUT_DIR, then /output.
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main(argv):
    validate(RECIPE)
    directory = output_dir(argv)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    data = RECIPE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    # Read the file back and verify it byte for byte: a truncated or
    # re-encoded write fails here instead of in front of the judge.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("entry.txt does not match the recipe")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
