"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for
bounties on make.fun to the entry output file.
"""

import os
import sys


PUNCHLINE = (
    "They chase the rubric, lose to it, and then write up the loss as "
    "'a bold experiment' \u2014 a participation trophy with a thesaurus."
)


def _from_entry_out(value):
    if os.path.isdir(value) or value.endswith(os.sep):
        return os.path.join(value, "entry.txt")
    return value


def _from_output_dir(value):
    return os.path.join(value, "entry.txt")


def resolve_entry_destination():
    """Resolve where the roast goes.

    ENTRY_OUT (file or directory) wins, then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt, then the working directory as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        return _from_entry_out(entry_out)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return _from_output_dir(output_dir)

    if os.path.isdir("/output"):
        return "/output/entry.txt"

    return os.path.join(os.getcwd(), "entry.txt")


def emit_roast():
    destination = resolve_entry_destination()
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(PUNCHLINE + "\n")
    sys.stdout.write(PUNCHLINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit_roast())
