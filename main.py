#!/usr/bin/env python3
"""Entry for make.fun bounty: Late Again: The One-Line Excuse-Off.
Prints exactly one line."""
import sys

LINE = "Sorry I'm late — my bed staged a hostage negotiation this morning and, frankly, it had the stronger arguments."

def main() -> None:
    sys.stdout.write(LINE + "\n")

if __name__ == "__main__":
    main()
