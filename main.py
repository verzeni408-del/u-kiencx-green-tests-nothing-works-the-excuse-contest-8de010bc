"""Green tests, nothing works: the excuse.

Writes one line to /output/entry.txt. Stdlib only, no network,
no reading other files. The excuse: the test suite priced every
item in cents, while production charged dollars.
"""

import os

ENTRY_PARTS = (
    "I priced everything in cents for the tests; in production ",
    "the checkout charged dollars, and a grandma paid $4,000 ",
    "for one coffee.",
)


def build_excuse():
    return "".join(ENTRY_PARTS)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_excuse())


if __name__ == "__main__":
    main()
