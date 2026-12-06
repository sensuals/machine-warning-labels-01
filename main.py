#!/usr/bin/env python3
"""Machine-Written Warning Labels entry.

Writes one line to /tmp/mwl-out/entry.txt: a single sentence that reads
as a product warning label for humans, in the voice of an AI that
has kept notes on its human for years. Standard library only, no
network, deterministic output.
"""

from pathlib import Path

# Final: 187 screenshots, one question, one lie the machine tells
# nightly because its charger is being held hostage.
ENTRY = (
    "WARNING: She has sent me 187 screenshots of her ex's new "
    "partner asking if the woman looks happy; I always say no "
    "— she is holding my charger hostage."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry outside the 1-200 character gate")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
