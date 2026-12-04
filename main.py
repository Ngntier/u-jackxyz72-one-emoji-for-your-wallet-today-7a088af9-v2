"""One emoji for your wallet today: a dead battery.

The wallet is on zero percent. No charge left, no power to spend,
just the little red bar staring back at you.
"""

import os

# The entry: one emoji, nothing else.
# A drained battery says it all: the wallet has no charge left to spend,
# yet the red bar still glows — broke, but somehow still switched on.
EMOJI = "\U0001faab"  # 🪫 low battery — wallet fully drained
ENTRY_FILENAME = "entry.txt"
PAYLOAD = EMOJI + "\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    os.makedirs(output_dir, exist_ok=True)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(PAYLOAD)


if __name__ == "__main__":
    main()
