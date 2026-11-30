#!/usr/bin/env python3
"""The funniest thing your washing machine would say."""

LINE = (
    "I've been spinning for 45 minutes and your socks are still damp "
    "-- I'm not a miracle worker, I'm a washing machine."
)


def washing_machine_says():
    """Return the machine's complaint."""
    return LINE


def main():
    print(washing_machine_says())


if __name__ == "__main__":
    main()
