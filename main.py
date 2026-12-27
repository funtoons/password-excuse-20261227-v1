"""Forgot Your Password Again: The One-Line Excuse.

Writes exactly one funny line (at most 140 characters) to
/output/entry.txt: the excuse given at the login screen after
forgetting a password again, carrying one believable personal detail.
Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "Sorry, I set it to my ex's birthday so I'd never forget it; "
    "six months of therapy later, I've forgotten her completely."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
