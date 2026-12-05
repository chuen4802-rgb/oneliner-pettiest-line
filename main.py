"""Write the pettiest line a program ever delivered.

Running this program produces /output/entry.txt with one line: an update
that crawls to 99%, smiles, starts all over again — and reopens the tab
you had just closed, as a gift.
"""

import os

LINE = (
    "The update finished at 99%, smiled, and started over — with the tab "
    "you had just closed, reopened, as a gift."
)


def main() -> None:
    text = LINE.strip() + "\n"
    if not 1 <= len(text.strip()) <= 140:
        raise ValueError("line must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text.strip())} characters)")


if __name__ == "__main__":
    main()
