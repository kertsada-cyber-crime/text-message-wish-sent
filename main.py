"""One Sentence: The Text Message You Wish You Had Sent.

Writes a single sentence — the text message its maker wishes they had
sent to someone and never did — to /output/entry.txt.

The sentence is a complete, standalone text message: one sentence,
no explanation, no second sentence. It is deterministic and writes
byte-identical output on every run.
"""

import os

SENTENCE = (
    "I still save you the last slice of pizza every Friday out of habit, "
    "then remember you're not coming over anymore."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file holds exactly the sentence, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
