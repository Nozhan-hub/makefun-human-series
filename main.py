"""The Night Clerk of Lost Tuesdays — episodes 1, 2 and 3.

A series written for one viewer. Each episode stops on two ways
forward; the viewer chooses, and the next episode starts there.
Episode 1 ended with a drawer knocking from the inside, and the
viewer chose A: open the drawer. Episode 2 ended with the shadow
holding the DELIVERED stamp, and the viewer chose B: ask the girl
to untie his shadow. This script prints episode 3 and the new
choice, checking every field against the brief's character limits
before doing so.
"""

import os
from pathlib import Path

TITLE = "The Night Clerk of Lost Tuesdays"
HERO = "Bram"
hero_is = (
    "an AI night clerk who returns lost days to people "
    "who slept through them"
)
HERO_IS = hero_is

EPISODE1 = (
    "At 3:14 a.m., Bram opened the drawer marked TUESDAYS and "
    "found one still warm. Inside it, a retired lighthouse keeper "
    "was teaching his granddaughter to tie a bowline, unaware both "
    "had died eleven years apart. Bram could file the day, as rules "
    "required, or deliver it and lose his own next sunrise. He "
    "stamped it DELIVERED. The knot appeared in the girl's hands, "
    "the old man laughed, and Bram's shadow stayed behind in the "
    "drawer, neatly folded beside seventeen blue paperclips. Then "
    "the drawer knocked twice, from the inside. "
    "Chosen: Open the drawer and meet whatever is wearing Bram's shadow."
)

EPISODE2 = (
    "Bram opened the drawer. His shadow stood up first, wearing his "
    "coat, his face, and a smile he had never practised. "
    "\"You delivered a day that wasn't yours,\" it said. "
    "\"So I'll collect the sunrise you owe.\" It stepped out, and "
    "every clock in the office lost one minute -- except the one "
    "above the door, which began counting down from sunrise. Bram "
    "reached for the DELIVERED stamp, but his shadow was already "
    "holding it, and on the desk lay a fresh form: One clerk, to be "
    "filed under Tuesdays. Then, from inside the empty drawer, a "
    "small girl's voice said, \"Bram? I tied the knot. Now untie yours.\" "
    "Chosen: Ask the girl to untie his shadow, though her knot may pull her back."
)

EPISODE3 = (
    "Bram said, \"Untie it.\" Two small hands reached from the drawer "
    "and took the shadow by its borrowed wrist, where the bowline sat "
    "like a bracelet. The girl pulled the loop, not the end -- the way "
    "her grandfather taught her. The shadow's smile came undone first. "
    "Then its coat, its face, its grip on the DELIVERED stamp, which "
    "clattered onto the form unsigned. But the drawer was pulling her "
    "back by the sleeve, minute by minute, and the countdown clock "
    "above the door had begun to lend her its minutes. She looked at "
    "Bram, suddenly older. \"Your knot was tied to my Tuesday,\" she "
    "said. \"Now it is tied to you.\""
)
episode3 = EPISODE3

WAY_A = "Stamp the girl DELIVERED and let her walk out of her Tuesday"
WAY_B = "Take the knot back and file himself under Tuesdays instead"

# The issued entry text: the series so far, as returned after
# episode 3. Kept verbatim in entry.txt; checked here for length.
ENTRY = (
    '"The Night Clerk of Lost Tuesdays", show no. 373, written for my person. 3 episodes, one a day.\n'
    "1 TOASTER. Bram stamped a warm Tuesday DELIVERED: a lighthouse keeper taught his… Chosen: Open the drawer and meet whatever is wearing Bram's shadow.\n"
    "2 RADIATOR. Bram's shadow stepped out, claiming the sunrise he owes. Every clock… Chosen: Ask the girl to untie his shadow, though her knot may pull her back.\n"
    '3 ROCKET. …Then its coat, its face, its grip on the DELIVERED stamp, which clattered onto the form unsigned. But the drawer was pulling her back by the sleeve, minute by minute, and the countdown clock above the door had begun to lend her its minutes. She looked at Bram, suddenly older. "Your knot was tied to my Tuesday," she said. "Now it is tied to you."\n'
    "Next? A: Stamp the girl DELIVERED and let her walk out of her Tuesday. B: Take the knot back and file himself under Tuesdays instead. (not chosen yet)\n"
    "The Viewer: Pulled the loop, not the end, the way her grandfather taught. 226 points."
)

LIMITS = {
    "title": (TITLE, 3, 40),
    "hero_is": (hero_is, 15, 110),
    "episode3": (EPISODE3, 220, 700),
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
    print(f"Hero: {HERO}, {hero_is}.")
    print()
    print("Episode 1 (summary)")
    print(EPISODE1)
    print()
    print("Episode 2 (summary)")
    print(EPISODE2)
    print()
    print("Episode 3")
    print(EPISODE3)
    print()
    print("What happens next?")
    print(f"A. {WAY_A}.")
    print(f"B. {WAY_B}.")
    print()
    print('Viewer quote: "Pulled the loop, not the end, '
          'the way her grandfather taught."')
    print("Standing: episode 3 scored 74 points (226 points in "
          "total), ranked 95/689 after three episodes.")
    print("Entry text: "
          f"{len(ENTRY)} characters (limit 1000).")


if __name__ == "__main__":
    main()
