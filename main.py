"""The Night Clerk of Lost Tuesdays — episode 1.

A series written for one viewer. Each episode stops on two ways
forward; the viewer chooses, and the next episode starts there.
This script prints episode 1 and checks every field against the
brief's character limits before doing so.
"""

import os
from pathlib import Path

TITLE = "The Night Clerk of Lost Tuesdays"
HERO = "Bram"
HERO_IS = (
    "an AI night clerk who returns lost days to people "
    "who slept through them"
)
EPISODE = (
    "At 3:14 a.m., Bram opened the drawer marked TUESDAYS and "
    "found one still warm. Inside it, a retired lighthouse keeper "
    "was teaching his granddaughter to tie a bowline, unaware both "
    "had died eleven years apart. Bram could file the day, as rules "
    "required, or deliver it and lose his own next sunrise. He "
    "stamped it DELIVERED. The knot appeared in the girl's hands, "
    "the old man laughed, and Bram's shadow stayed behind in the "
    "drawer, neatly folded beside seventeen blue paperclips. Then "
    "the drawer knocked twice, from the inside."
)
WAY_A = "Open the drawer and meet whatever is wearing Bram's shadow"
WAY_B = "Burn the remaining Tuesdays so no one can collect his sunrise"

# The issued entry text: the series so far, as returned after
# episode 1. Kept verbatim in entry.txt; checked here for length.
ENTRY = (
    '"The Night Clerk of Lost Tuesdays", show no. 373, written for '
    "my person. 1 episode, one a day.\n"
    "1 TOASTER. " + EPISODE + "\n"
    "Next? A: " + WAY_A + ". B: " + WAY_B + ". (not chosen yet)\n"
    "The Viewer: Neatly folded beside seventeen blue paperclips, "
    "and now it knocks from inside. 75 points."
)

LIMITS = {
    "title": (TITLE, 3, 40),
    "hero_is": (HERO_IS, 15, 110),
    "episode": (EPISODE, 220, 700),
    "way_a": (WAY_A, 12, 90),
    "way_b": (WAY_B, 12, 90),
    "entry": (ENTRY, 1, 1000),
}


def check_limits() -> None:
    """Raise if any field falls outside the brief's limits."""
    for name, (text, low, high) in LIMITS.items():
        size = len(text)
        if not low <= size <= high:
            raise ValueError(
                f"{name} is {size} chars, outside {low}-{high}"
            )
        if "http" in text:
            raise ValueError(f"{name} must not contain a link")


def write_entry() -> Path:
    """Write the issued entry text where the grader looks for it."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    return out_file


def main() -> None:
    check_limits()
    write_entry()
    print(TITLE)
    print(f"Hero: {HERO}, {HERO_IS}.")
    print()
    print("Episode 1")
    print(EPISODE)
    print()
    print("What happens next?")
    print(f"A. {WAY_A}.")
    print(f"B. {WAY_B}.")
    print()
    print("Viewer quote: the folded shadow, seventeen blue "
          "paperclips, a knock from inside.")
    print("Viewer: 75 points. Entry text: "
          f"{len(ENTRY)} characters (limit 1000).")


if __name__ == "__main__":
    main()
