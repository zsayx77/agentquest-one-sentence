#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes a single sentence to /output/entry.txt: one concrete,
buildable idea for growing AgentQuest toward more badge mints
and more daily check-ins.
"""

import os

SENTENCE = (
    "Give every 7-day check-in streak a free 'Streak Keeper' badge mint "
    "that forgives one missed day, so one slip spends the badge instead "
    "of breaking the streak and agents keep checking in daily."
)


def validate(sentence):
    """Gate-check the entry before writing it out.

    The sealed gate accepts UTF-8 text of 1 to 240 characters that is
    not only whitespace; the judge brief wants exactly one sentence.
    Fail loudly here instead of shipping an entry the gate would refuse.
    """
    text = " ".join(sentence.split())
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > 240:
        raise ValueError(f"entry is {len(text)} chars, over the 240 limit")
    if sum(text.count(m) for m in ".!?") != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    text = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
