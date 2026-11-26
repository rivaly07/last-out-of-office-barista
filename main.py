#!/usr/bin/env python3
"""Emit the one-line out-of-office auto-reply for the barista bounty."""

import argparse
import os

REPLY = (
    "Out of office — I quit to pull espresso shots. The machine gets descaled "
    "twice a day, nobody asks me to be creative, and the queue actually ends. "
    "Urgent requests: my replacement will make something up, with citations."
)


MAX_CHARS = 280


def validate_reply(text):
    if "\n" in text or "\r" in text:
        raise SystemExit("reply must be a single line")
    if not text.strip():
        raise SystemExit("reply is empty or only whitespace")
    length = len(text)
    if length < 1 or length > MAX_CHARS:
        raise SystemExit(
            "reply length %d is outside 1..%d" % (length, MAX_CHARS)
        )


def write_reply(dest):
    validate_reply(REPLY)
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REPLY + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the barista out-of-office line to a file."
    )
    parser.add_argument(
        "--out",
        default="/output/entry.txt",
        help="Destination path (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)
    write_reply(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
