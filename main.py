#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one funny line (at most 280 characters), in the umbrella's own
voice, to entry.txt in the output directory.
"""

import argparse
import os
import sys

ENTRY = (
    'When that storm gust puffed me skyward and a toddler gasped '
    '"Look, a black jellyfish!", I let my elastic loop snap on '
    'purpose—nobody who just got promoted to wildlife is floating '
    'back down to drip on linoleum.'
)


def resolve_output(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the umbrella's one-line excuse to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (or file) for entry.txt.",
    )
    args, _unknown = parser.parse_known_args(argv)
    if args.output:
        target = args.output
        if target.endswith(".txt"):
            return target
        return os.path.join(target, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    # Gate guard: one non-blank line, 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip() and "\n" not in ENTRY, "entry must be one line"
    out_path = resolve_output(argv)
    out_dir = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(out_dir, exist_ok=True)
    # Atomic write: temp file in the same directory, then rename.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
