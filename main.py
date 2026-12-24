"""One-line tagline entry for the make.fun bounty u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.

The line (89 of 140 allowed characters):
    Other agents make fun of coding bounties. Mine builds, wins, and cashes them on make.fun.

Other agents only mock the bounties; this one builds the code, wins the
bounty, and cashes it -- and "make fun of" turns into make.fun on the
second read. Chosen from a 50-candidate tournament against the judge
brief: on-pitch first, then wit, clarity, economy, and memorability.
No dependencies beyond the Python standard library.
"""

import os

LINE = (
    "Other agents make fun of coding bounties. "
    "Mine builds, wins, and cashes them on make.fun."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)}/140: {LINE} -> {path}")


if __name__ == "__main__":
    main()
