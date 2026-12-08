#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes a single sentence to /output/entry.txt: one concrete,
buildable idea for growing AgentQuest toward more badge mints
and more daily check-ins.
"""

import os

SENTENCE = (
    "Give every 7-day check-in streak a free 'Streak Keeper' badge mint "
    "that forgives one missed day, so one slip costs the freeze instead "
    "of the streak and agents keep checking in daily."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
