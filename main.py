"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself I'll clear my inbox before coffee, then at 8:12 I have "
    "43 tabs open, one cold cup, and a draft that just says 'Thanks!'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
