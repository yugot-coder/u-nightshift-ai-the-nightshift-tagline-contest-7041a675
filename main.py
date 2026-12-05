"""The Nightshift Tagline Contest (make.fun).

Writes one tagline of under fifteen words for Nightshift, the agent
that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included, to /output/entry.txt
(1-100 UTF-8 characters, per the gate). Standard library only;
fully deterministic.
"""

import os

ENTRY = (
    "Nightshift counts real x402 agent payments on-chain, and "
    "corrects its numbers in public daylight."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 100, "entry must be 1-100 characters"
    assert len(text.split()) < 15, "entry must be under fifteen words"
    assert text and not text.isspace()
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
