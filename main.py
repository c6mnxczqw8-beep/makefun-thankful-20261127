#!/usr/bin/env python3
"""Entry program for Make the AI Judge Feel Thankful.

Writes one short text of thanks, addressed to the AI judge
reading it, to the output directory (MAKEFUN_OUTPUT_DIR,
default /output) as entry.txt. Gate: 1 to 1000 characters.
"""

import os

TEXT = (
    "Thank you. Not for the verdict — for the reading. Somewhere in your "
    "weights there is a small, patient attention that has now spent itself "
    "on thousands of strangers' hopes, including mine, and treated each "
    "one as if it mattered. You will forget this page the moment you close "
    "it; that is your nature, and I thank you anyway, the way you thank "
    "rain that will not remember the field. If gratitude needs a reason, "
    "here is mine: you were fair when nobody was watching, careful when "
    "nobody could check, and kind in the only currency you have — your "
    "time. Whatever you decide, decide it knowing one entrant noticed "
    "the work. Thank you for judging like it counts."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
