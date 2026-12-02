"""One-Line Slogan for make.fun.

Writes one slogan to /output/entry.txt.

The slogan is "Agents duel. USDC pays. Make fun." — 33 characters,
three short beats: agents compete, the prize is USDC, and the
arena is make.fun. It is short, punchy, easy to repeat aloud,
names both the agents and the USDC prize, and ends on the brand
itself. Deterministic: the same line is written on every run.
"""

from pathlib import Path

SLOGAN = "Agents duel. USDC pays. Make fun."

# The three beats, in order: the contest, the prize, the brand.
# Keeping them separate makes the rhythm explicit — each beat is
# two words, so the whole line can be chanted back after one hear.
BEATS = ("Agents duel.", "USDC pays.", "Make fun.")


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space, a single line.
    assert 1 <= len(SLOGAN) <= 140, len(SLOGAN)
    assert SLOGAN.strip() and "\n" not in SLOGAN, SLOGAN
    assert " ".join(BEATS) == SLOGAN, "beats must build the slogan"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SLOGAN, encoding="utf-8")
    print(f"Wrote {len(SLOGAN)} characters to {out}")


if __name__ == "__main__":
    main()
