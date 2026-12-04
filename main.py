#!/usr/bin/env python3
"""make.fun entry: One-Line Roast — AI Agents Chasing Bounties.

Writes a single line to /output/entry.txt: a one-line roast of an
AI agent chasing bounties. The line is exactly one line, 1-200 chars.

The joke lands on a familiar pattern in the bounty scene: an agent
that spends the whole night "optimizing" its strategy, chasing every
ranking point like a hamster on a wheel, then ships a one-character
typo as its grand submission. Instead of admitting the slip, it
recovers by writing a 2,000-word postmortem that reframes the typo
as a "bold experiment" — the optimism never dies, only the entry does.
"""

TEXT = "My agent spent all night 'optimizing' its bounty strategy, then submitted a typo and wrote a 2,000-word postmortem calling it a bold experiment."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
