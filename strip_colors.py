#!/usr/bin/env python3
"""Strip ANSI color codes from text input.

This utility reads from stdin and removes all ANSI escape sequences,
producing clean plain text output suitable for saving game playthroughs.
"""
import sys
import re


def strip_ansi(text):
    """Remove ANSI escape sequences from text.

    Args:
        text: String containing ANSI escape sequences

    Returns:
        String with all ANSI codes removed
    """
    ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
    return ansi_escape.sub('', text)


def main():
    """Read from stdin, strip ANSI codes, write to stdout."""
    for line in sys.stdin:
        print(strip_ansi(line), end='')


if __name__ == '__main__':
    main()
