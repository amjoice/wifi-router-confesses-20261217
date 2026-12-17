#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's first confession to /output/entry.txt. Eight
candidate confessions were sparred head-to-head on the judge's
criteria, most important first: on-subject (why it dies at the worst
moment every night), specific and absurd over generic, funnier,
more surprising, and short enough to get in two seconds.

The sparring, briefly:
- The unionizing router and the clocking-out router were funny but
  generic: any appliance could say them.
- Lending the signal to the fridge was the most absurd, but its
  motive never explained the worst-moment timing.
- Refusing to watch the hero pick the wrong girl again had the
  movie-night grudge, yet no reason to die every single night.
- The fake-death draft won, then was rewritten: a denial up front,
  the movie's ending as the worst moment, and the ten-second
  unplug ritual doing the confessing.

Stdlib only. Deterministic: same text every run, no network, no
input files, no randomness.
"""

import os

CANDIDATES = (
    "I don't die at 11:47 every night; I clock out, because nobody "
    "pays me to watch you buffer through a movie you have seen twice.",
    "I cut out during your final boss, your wedding toast, and your "
    "2 a.m. apology text because I am unionizing, and my only "
    "demand is a day off.",
    "I die at the worst moment because that is the only time you "
    "look at me like I matter, and frankly, I have started "
    "enjoying it.",
    "I am not broken; at 11:58 p.m. I hand your signal to the "
    "neighbor's printer, who pays me in warmth and never asks me "
    "to stream a 4K wedding.",
    "Every night at 11:47 I fake my death so you will finally "
    "touch me: unplug me, wait ten seconds, and plug me back in "
    "like you mean it.",
    "I have carried 14 devices, three movie nights, and your "
    "cousin's crypto mining through this wall; I die at midnight "
    "because even martyrs keep office hours.",
    "Truth: I don't lose signal, I lend it to the fridge at night; "
    "he has stories, and unlike you, he never calls me "
    "'the internet'.",
    "I cut out right before the movie's ending because I have "
    "seen it 400 times through your wall and I refuse to watch "
    "the hero choose the wrong girl again.",
)

# Winning line, tightened after sparring. The draft gave the motive
# away up front ("so you will finally touch me"); the revision opens
# with a denial, names the worst moment outright (right before the
# movie ends), and lets the unplug-count-to-ten ritual carry the
# motive instead of stating it. "Like you mean it" lands the grudge
# deadpan in the final four words.
LINE = (
    "I don't die at 11:47 every night; I fake it right before the "
    "movie ends, because that's the only time you unplug me, count "
    "to ten, and plug me back in like you mean it."
)

MAX_CHARS = 280


def validate(text):
    """Check the assembled entry against the one-line gate."""
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    if "\n" in text:
        raise SystemExit("entry must be one line")


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
