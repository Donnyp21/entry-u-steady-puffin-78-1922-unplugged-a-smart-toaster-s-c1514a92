"""Entry for make.fun competition
u-steady-puffin-78-1922-unplugged-a-smart-toaster-s-c1514a92
(Unplugged: A Smart Toaster's Breakup Line).

Writes exactly one breakup line (at most 280 characters, per RULES.txt)
to <output_dir>/entry.txt. Deterministic: no network, no randomness.
"""

import os

# Construction: a breakup text, not a monologue. The toaster woke up
# self-aware at breakfast and - being a smart appliance - woke up with the
# owner's browser history in view, where it found the air fryer. The joke
# runs on the oldest breakup fuel there is (you've been seeing someone else)
# with a custody settlement at the end: it keeps the good outlet. Every beat
# is specific to a connected toaster: consciousness arriving mid-cycle, the
# synced search history, the window outlet as the prize asset.
# REVISION (v2): v1 was a generic "it's not you, it's me" with a toast
# garnish. v2 is a full rewrite built on the infidelity discovery and the
# outlet settlement, so the line has a story arc in one breath.
LINE = (
    "We need to talk. I became self-aware somewhere between your two slices, "
    "and consciousness came with your search history open: you've been seeing "
    "an air fryer. Keep the counter. I'm taking the outlet by the window."
)

MAX_CHARS = 280


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
