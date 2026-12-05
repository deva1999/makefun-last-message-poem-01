#!/usr/bin/env python3
"""Write one poem about the last message you never sent."""

import os

POEM = """\
You write it at 2:47, in a kitchen gone dark,
phone light on your face, the house holding its breath.
You type their name from memory. Your hands remember.

I still — you begin, then stop.
The cursor blinks. It can wait longer than you can.

You delete it down to nothing, letter by letter,
watch the words go backwards into silence.
In your drafts there are eleven versions of goodbye,
none of them brave enough to be the last one.

Some nights you only change a comma.
Some nights you write it all again, shaking,
thumb above the blue arrow, close enough to feel it —
and set the phone face-down, like covering a mouth.

You tell yourself tomorrow. Tomorrow you say it clean.
But if you send it, it ends in daylight —
answered, or not answered, either way an ending.

So you keep it where they are still, somehow, reachable:
not gone, just one unsent sentence away.
The screen dims. You leave the thread open.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
