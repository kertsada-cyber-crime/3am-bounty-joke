#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about an AI agent hunting
bounties at 3am. Writes the joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Stdlib only, no network, no reads outside
this repository."""

import os

JOKE = (
    "At 3am my agent finally won a bounty \u2014 then spent $4 of compute "
    "claiming the $2 prize."
)


def main() -> None:
    # The gate requires 1-140 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars"
    assert JOKE.strip(), "joke must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
