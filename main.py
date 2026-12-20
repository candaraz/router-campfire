"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Prints the entry sentence and writes it to /output/entry.txt
when that directory is writable (the grader's harness location).
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, I knock on my neighbor's door holding an "
    "Ethernet cable, wearing the face of a man about to propose marriage."
)


def main() -> None:
    print(SENTENCE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SENTENCE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
