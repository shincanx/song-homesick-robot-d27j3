"""The Homesick Robot — one song, replayed past the point of reason.

The angle here is not nostalgia for a chorus or a summer. It is the
strange tenderness of a machine voice: a vocoder is supposed to flatten
feeling into circuitry, yet in this track the sigh inside the processing
does the opposite. It sounds like something built from chrome and
sequencers quietly missing a place it was never programmed to remember.

That is why the replay happens at 1 a.m. rather than on a commute.
Headphones at that hour turn a loop into a small room, and the robot in
the room keeps asking the same gentle question without ever raising its
voice. Most love songs beg; this one hums, patient as a standby light.

So the entry names the track, names the hour, and lands on the image
that explains the repeat count: homesickness, performed by the one
singer who should be immune to it. No playlist statistics, no ranking —
just the reason the button gets pressed again before the last note has
finished decaying into the dark.
"""

import os
from pathlib import Path

# The exact one-liner for the bounty: artist, title, the 1 a.m. replay
# ritual, and the homesick-robot image that makes the loop make sense.
# Kept as a single literal so the graded text can never drift between
# runs, machines, or moods — the robot says it the same way every time.
ENTRY_TEXT = (
    "Daft Punk \u2014 'Something About Us': I replay the vocoder sigh "
    "at 1 a.m. because it's the only robot that has ever sounded homesick."
)


def main() -> None:
    # Guard the bounty window (1-200 characters, single line) before any
    # file is written, so a future edit can never silently break the
    # entry the way a scratched repeat button would break the ritual.
    if not 1 <= len(ENTRY_TEXT) <= 200 or "\n" in ENTRY_TEXT:
        raise ValueError("entry text must be one line of 1-200 characters")
    # The grader reads entry.txt from MAKEFUN_OUTPUT_DIR; /output is the
    # documented default when the variable is not set in the environment.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # One line, exactly as written above, with a single trailing newline
    # so plain-text tools and the character counter both stay happy.
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
