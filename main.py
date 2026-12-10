#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.

The sentence is a concrete, buildable change to AgentQuest's profile and
check-in loop: surface the next badge, the check-in that unlocks it, and a
countdown to the mint, so the unfinished badge pulls the user back daily.
"""

import os

SENTENCE = (
    "Show each user's next badge on their profile with the exact check-in "
    "that unlocks it and a countdown to the mint, so the unfinished badge "
    "pulls them back to check in every day."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate only accepts 1 to 240 characters: fail loudly rather than
    # ever writing a sentence the judge cannot see.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError(f"sentence is {len(SENTENCE)} chars, gate wants 1-240")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(SENTENCE)
    print("chars:", len(SENTENCE))


if __name__ == "__main__":
    main()
