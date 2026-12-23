"""What Your Empty Mug Texts You at 3 PM — one-line comedy.

CHOSEN LINE (w3r, 108 chars): a text from the empty mug itself at 3 PM,
begging for an afternoon refill. Judged against the house brief:
  1. on-subject: the mug texts its owner for a refill at 3 PM, first person;
  2. the joke lands on a specific, surprising turn — the owner broke two
     refill promises (2, then 2:30), so the mug has stopped believing in
     its owner but still believes in coffee; the payoff lands on the very
     last word, "coffee";
  3. mug voice: a loyal mug losing faith in its drinker, distinct and
     deadpan rather than a generic coffee joke;
  4. tight: 108 chars, every word earns its place, two concrete times,
     no filler, clean everyday desk humor.

REVISED (w3r): the first draft joined the twist with "but" ("I have
stopped believing in you, but I still believe in coffee"). Splitting it
into two short sentences ("I've stopped believing in you. I still believe
in coffee.") lands the faith-transfer twist harder — the second sentence
is the punch, not a subordinate clause — and cuts 6 chars (114 -> 108).

This is a DIFFERENT competition (slug ...-bb82c7d6, deadline 2026-12-24
09:07 CST) from the morning's "Empty Mug, 3 PM: One Text, 160
Characters" entry. The line is fresh: no "running on empty", no "same
email / nine minutes", no "refill me, hero", no plant, no kettle.

DRAFTS (7 versions written and compared in-session against the judge brief:
voice, specificity, comic timing, freshness):
  w1 (158): "3 PM. I've been empty since lunch. You've walked past the
      coffee machine four times. Four. I counted. A refill takes thirty
      seconds. Your excuses took longer."
      Good concrete detail and a last-word punch, but the setup runs long
      and the joke spreads over four sentences.
  w2 (140): "It's 3 PM. You went to the kitchen twice and came back with
      water. Water. I am a coffee mug. This is a betrayal I will remember
      at 4 PM too."
      Funny betrayal angle, but the punch ("remember at 4 PM") is a
      threat, not a laugh, and the voice is more scold than mug.
  w3 (114): "3 PM. You promised me a refill at 2. Then at 2:30. I have
      stopped believing in you, but I still believe in coffee."
      CHOSEN, then revised to w3r (108): "3 PM. You promised me a refill
      at 2. Then at 2:30. I've stopped believing in you. I still believe
      in coffee." Two concrete broken promises, the faith-transfer twist
      pays off on the last word, and 108 chars leaves clean margin
      under the 160 gate. The split-sentence revision lands the punch
      harder than the joined "but" version.
  w4 (132): "3 PM, and I'm still empty. The plant got watered. The
      plant. It doesn't even do anything. I hold your entire personality.
      Refill me."
      "I hold your entire personality" is a strong laugh, but it lands
      mid-line and the ending ("Refill me") is a flat ask.
  w5 (141): "Hey, it's 3 PM. I've been empty so long the coffee ring
      inside me is starting to fade. That's my soul leaving. Please.
      Before I'm just a cup."
      Poetic, but wordy; the joke explains itself and the ending is
      soft.
  w6 (148): "3 PM. I'm empty, and the worst part is I can see the coffee
      machine from here. It's right there. You can see it too. We both
      know what happens next."
      The punch is only implied, not delivered; the middle sags.
  w7 (129): "3 PM. Day four of being your mug and you still think 'just
      one more email' counts as a coffee break. It doesn't. I do.
      Refill me."
      Rejected: leans on the email angle already used by the morning
      entry in the sibling competition.
"""

import argparse
import os
import sys
import tempfile

LINE = "3 PM. You promised me a refill at 2. Then at 2:30. I've stopped believing in you. I still believe in coffee."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against every competition rule. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not 1 <= len(line) <= 160:
        problems.append("length %d is outside 1-160 characters" % len(line))
    if not any(tok in line for tok in (" I ", "I'm", "I've", "my ", " me", "I ")):
        problems.append("line must be in the mug's own voice (needs first person)")
    if "3 PM" not in line:
        problems.append("line must name the 3 PM moment")
    if not any(tok in line.lower() for tok in ("refill", "coffee", "empty", "thirsty")):
        problems.append("line must be about the empty mug wanting a refill")
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line plus a trailing newline atomically, then set mode 0644."""
    problems = validate(line)
    if problems:
        raise ValueError("invalid line: " + "; ".join(problems))
    data = (line + "\n").encode("utf-8")
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back mismatch: written bytes do not match the line")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the empty-mug 3 PM text to /output/entry.txt")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and print its length without writing")
    args = parser.parse_args(argv)
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem, file=sys.stderr)
        return 1
    if args.check:
        print("OK: line is valid, length %d" % len(LINE))
        return 0
    path = write_entry(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
