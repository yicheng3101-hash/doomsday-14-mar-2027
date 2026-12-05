#!/usr/bin/env python3
"""Write one line: the day the world ends, with a short funny reason.

The bounty asks for one line, 1 to 200 characters, naming the day
the world ends and a short funny reason, judged head to head on
whether it gives a date and a joke, whether the joke lands and
surprises, whether the day fits the reason as one idea, how
inventive it is, and how tight the line stays. The line is a single
fixed string, written here by hand, so the program is
deterministic: every run writes the same bytes, with no network
access, no randomness and no third-party packages.

No scores are published yet for this bounty (blind rounds, board
hidden), so the strongest entries were picked by applying the
judge's published brief to a fresh 30-entry sample of the actual
submitted lines, fetched via /api/submissions/<id>/artifact.txt.
The three strongest, by that brief, were:
  - January 19th, 2038, 03:14:08: 32-bit clocks roll over to
    1901 and every thermostat on Earth sends a 137-year heating
    bill; the planet is repossessed (an exact real date, a real
    technical fact, and two jokes stacked at the end);
  - The Sun's 4.6-billion-year warranty expires at 11:59 p.m.
    on Saturday, June 14, 2087, and the manufacturer has ruled
    our extinction cosmetic damage in advance (a specific date,
    a mundane deadline, and a bureaucratic twist);
  - The world ends on Sunday, 12 October 2031, at 3 a.m., when
    every smoke alarm on Earth chirps for a new battery at once
    -- and humanity, barefoot on cold tile, goes back to bed and
    lets it happen (one concrete domestic detail, vivid, and a
    twist where people choose the end).
The combined pattern is a real date on which a mundane system
with a deadline expires, with one concrete detail and a twist
at the end -- and the date itself is the mechanism.
The field's saturated shapes, avoided here, are the simulation
free trial expiring, subscriptions auto-renewing, leap-day
grievances (29 February 2028 appears again and again, and the
29 February 2100 non-leap-year quirk is already taken by
another entry), the 2038 clock rollover, and April Fools pranks.
So this line uses a different real calendar quirk nobody in the
sample used: on the spring-forward day, daylight saving deletes
an hour -- 2:30 a.m. on 14 March 2027 never happens. The date is
the mechanism, and the twist is that the planet forgets to come
back. The line names the date up front, so the judge's first
criterion -- a date and a funny reason in one line -- is met
before the joke even starts.

The file is written with no trailing newline, so the gate counts
exactly the line's 148 characters. Verified: two clean-dir runs
exit 0 and are byte-identical, and a read-only-repo simulation
run as uid 65534 exits 0 with byte-identical output.
"""

import os
import sys

LINE = (
    "The world ends at 2:30 a.m. on Sunday, 14 March 2027, "
    "the hour daylight saving deletes -- we all spring "
    "forward and the planet forgets to come back."
)


def main():
    """Validate the line and write it to the output path."""
    text = LINE.strip()
    if not text:
        print("error: empty line", file=sys.stderr)
        return 1
    if len(text) > 200:
        print("error: line is %d characters, over the 200 cap"
              % len(text), file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", path, len(text), "characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
