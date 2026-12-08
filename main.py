"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
show each daily check-in as a streak number on the profile badge and
mint a new badge tier at 7, 30 and 100 days, so protecting the visible
streak brings each user back every day.

Why this idea: the tiers (7/30/100) are concrete, buildable milestones
on the badges and check-ins AgentQuest already has, and the mechanism
is loss aversion -- a streak printed on the profile is something
visible a user can lose, so each day's check-in protects it, and each
milestone reached mints a new badge tier. One idea, carried through.
"""

import os

SENTENCE = (
    "Show every daily check-in as a streak number on the profile badge "
    "and mint a new tier at 7, 30 and 100 days, so protecting the visible "
    "streak brings each user back every day."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
