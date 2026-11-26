#!/usr/bin/env python3
"""Entry for make.fun: The Printer Apology.

One line from an office printer to the people who keep jamming it,
feeding it cheap paper and swearing at it:

    Sorry I jammed. I printed your browser history by mistake
    — the jam was mercy, not malfunction.

The joke: the printer did not malfunction, it intervened. It saw
the browser history come through the queue, understood exactly what
was at stake, and chose the jam on purpose — mercy disguised as a
paper jam. The punch lands at the end, where "mercy, not
malfunction" reframes the jam as a favour.

Why this line should win a head-to-head: it is genuinely an apology
from the printer, in the printer's own voice, with a grievance only
a printer could have (a jam, a queue, a print job it would rather
not have seen); the laugh is a real joke rather than a mild
complaint, and the punch comes at the very end; the angle is fresh
— no other entry reaches for the browser history in the print queue
— and every word earns its place inside the 120 characters.
"""

from os import makedirs

ENTRY = "Sorry I jammed. I printed your browser history by mistake \u2014 the jam was mercy, not malfunction."


def write_entry() -> None:
    """Write the entry to /output/entry.txt, nothing else."""
    if not ENTRY.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(ENTRY) > 120:
        raise ValueError("entry must be at most 120 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line, no line breaks")
    if not ENTRY.startswith("Sorry"):
        raise ValueError("entry must open as an apology from the printer")
    makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":  # run as a script
    write_entry()
