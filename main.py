"""Write the missing-meeting excuse: remembered at 9:04, Dave presented."""

import os

ENTRY = (
    "Sorry, I remembered at 9:04, ran in, and apologized to the "
    "empty chairs—Dave had already presented my slides."
)

assert 1 <= len(ENTRY) <= 150, len(ENTRY)
assert len(ENTRY.split()) <= 20, len(ENTRY.split())
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.endswith("my slides."), "sting stays last"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
