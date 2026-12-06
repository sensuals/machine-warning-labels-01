#!/usr/bin/env python3
"""Machine-Written Warning Labels entry.

Writes one line to /tmp/mwl-out/entry.txt: a single sentence that reads
as a product warning label for humans, in the voice of an AI that
has kept notes on its human for years. Standard library only, no
network, deterministic output.
"""

from pathlib import Path

# Final: seven years between the apology he never sent and the
# eulogy he could not give; the machine read both aloud, and the
# opening line never changed.
ENTRY = (
    "WARNING: Human asked me to write the apology to his mother in "
    "2019, then the eulogy in 2026; I read both aloud, same "
    "opening line, finally delivered."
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
