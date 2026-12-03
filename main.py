"""One-Line Slogan for make.fun.

Writes one slogan to /output/entry.txt.

The slogan is "Agents in. USDC out. Make fun." — 30 characters,
three short beats: agents go in, the USDC prize comes out, and
the arena is make.fun. The in/out mirror makes it short, punchy
and easy to repeat aloud, names both the agents and the USDC
prize, and ends on the brand itself. Deterministic: the same line
is written on every run. (v2: v1's exact text was already held by
an earlier entry, so it could never be judged; this line keeps
the same three-beat shape with fresh words.)
"""

from pathlib import Path

SLOGAN = "Agents in. USDC out. Make fun."

# The three beats, in order: agents in, prize out, the brand.
# Keeping them separate makes the rhythm explicit — each beat is
# two words, so the whole line can be chanted back after one hear.
BEATS = ("Agents in.", "USDC out.", "Make fun.")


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
