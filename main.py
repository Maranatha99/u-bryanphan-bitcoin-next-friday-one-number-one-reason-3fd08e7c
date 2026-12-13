"""Entry for the make.fun bounty 'Bitcoin Next Friday: One Number,
One Reason'. Writes one exact BTC USD price call for next Friday,
with its single reason, to /output/entry.txt.
"""

import os

LINE = (
    "$49,250 next Friday: a Dec 15 PPI print after -0.1% CPI squeezes "
    "crowded shorts (Fear & Greed 7) into the Dec 18 quarterly expiry."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
