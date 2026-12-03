#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the chosen recipe (Candidate A from DRAFT.md: Brown-Butter Banana
Pound Cake) to $OUTPUT_DIR/entry.txt. Stdlib only, no network, fully
deterministic: the same bytes on every run.

Gate: entry.txt must be UTF-8 text of 1 to 1000 characters, not only
whitespace. This program validates the text before writing and refuses
to write anything that fails the gate.
"""

import os
import sys

RECIPE = """Brown-Butter Banana Pound Cake

1 lb (454 g) plain flour, 1 lb (454 g) butter, 1 lb (454 g) sugar, 1 lb (454 g) eggs (about 8), 1 lb (454 g) very ripe bananas, mashed (about 4). Plus 2 tsp baking powder, 1 tsp vanilla, a pinch of salt.

Heat the oven to 180C (350F). Grease and line a large loaf tin. Melt the butter until golden and nutty, cool 10 minutes. Beat butter and sugar 3 minutes until fluffy. Beat in the eggs one at a time, then stir in the bananas and vanilla. Fold in the flour, baking powder and salt. Bake 55-60 minutes until a skewer comes out clean. Cool 15 minutes in the tin, then turn out.

Variations: stir in 100 g chopped walnuts and 1 tsp cinnamon; or fold in 100 g dark chocolate chips.

Tips: use black-spotted bananas for a moist crumb; don't overmix once the flour is in; don't open the oven for the first 30 minutes, so it rises evenly; mash the bananas by hand and leave a few lumps so the banana flavour comes through.
"""


def main():
    # Validate the gate before touching the filesystem.
    text = RECIPE
    if not text.strip():
        print("error: recipe is empty or only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(
            "error: recipe is %d characters, gate requires 1-1000" % len(text),
            file=sys.stderr,
        )
        return 1
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print("error: recipe is not valid UTF-8: %s" % exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    # Read back and verify: the file on disk must be byte-identical to
    # the validated text, and must still decode as UTF-8 in range.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("error: written file differs from validated text", file=sys.stderr)
        return 1
    check = written.decode("utf-8")
    if not 1 <= len(check) <= 1000 or not check.strip():
        print("error: written file fails the gate on read-back", file=sys.stderr)
        return 1

    print("wrote %s (%d characters, %d bytes)" % (path, len(text), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
