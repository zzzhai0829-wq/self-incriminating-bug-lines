"""Write one self-incriminating bug-report subject line to /output/entry.txt.

The line is built for the published judge brief: an ordinary reader gets
it in one breath, the reporter's own blunder is unmistakable, and the
turn lands on the last few words (face, thumb, then the dog's paw --
twice, because once could have been an accident).
"""

import os

LINE = (
    "Bank app locked me out after I tried my face, my thumb, "
    "and then my dog's paw twice"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
