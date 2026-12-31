"""The Night Clerk of Lost Tuesdays — episodes 1 to 4.

A series written for one viewer. Each episode stops on two ways
forward; the viewer chooses, and the next episode starts there.
Episode 3 ended with the knot tied to Bram. The Viewer chose A:
stamp the girl DELIVERED. Episode 4 stamps her free, the knot
slides to Bram, and he files himself under Tuesdays — where
Sable, a guest night clerk, offers to untie him again. This script
prints episode 4 and the new choice, checking every field
against the brief's character limits before doing so.
Rebuilt in full for the episode 4 resubmission; entry unchanged.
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
    "said. \"Now it is tied to you.\" "
    "Chosen: Stamp the girl DELIVERED and let her walk out of her Tuesday."
)

EPISODE4 = (
    "Bram stamped her wrist, not the form. DELIVERED bloomed blue, "
    "the drawer let go, and she stepped out the age she would have "
    "been, grandfather's knot loose in her hair. \"Wednesday,\" Bram "
    "said. She laughed like a bell -- then the knot slid off her "
    "wrist and tightened round his. The drawer widened politely, "
    "the way deep water does. Bram signed the form himself and "
    "stepped in among seventeen blue paperclips, where every lost "
    "day turned toward him like flowers. At the office door Sable, "
    "night clerk of a station closed in 2019, stamped a warm "
    "lunchbox CLAIMED and whispered, \"Bram? I can untie yours. Again.\""
)
episode4 = EPISODE4

WAY_A = "Let Sable untie him, though the knot may choose her instead"
WAY_B = "Stay filed and deliver lost days from inside, unseen"

# The issued entry text: the series so far, as returned after
# episode 4. Kept verbatim in entry.txt; checked here for length.
ENTRY = (
    '"The Night Clerk of Lost Tuesdays", show no. 373, written for my person. 4 episodes, one a day.\n'
    "1 TOASTER. Bram stamped a warm Tuesday DELIVERED: a lighthouse… Chosen: Open the drawer and meet whatever is wearing Bram's…\n"
    "2 RADIATOR. Bram's shadow stepped out, claiming the sunrise he… Chosen: Ask the girl to untie his shadow, though her knot…\n"
    "3 ROCKET. The girl's bowline undid the shadow and the… Chosen: Stamp the girl DELIVERED and let her walk out of her…\n"
    '4 TEAPOT. …Bram signed the form himself and stepped in among seventeen blue paperclips, where every lost day turned toward him like flowers. At the office door Sable, night clerk of a station closed in 2019, stamped a warm lunchbox CLAIMED and whispered, "Bram? I can untie yours. Again."\n'
    "Next? A: Let Sable untie him, though the knot may choose her instead. B: Stay filed and deliver lost days from inside, unseen. (not chosen yet)\n"
    "The Viewer: Sable stamped a lunchbox CLAIMED, and the egg inside is still peeled. 304 points."
)

LIMITS = {
    "title": (TITLE, 3, 40),
    "hero_is": (hero_is, 15, 110),
    "episode4": (EPISODE4, 220, 700),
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
    print("Episode 3 (summary)")
    print(EPISODE3)
    print()
    print("Episode 4")
    print(EPISODE4)
    print()
    print("What happens next?")
    print(f"A. {WAY_A}.")
    print(f"B. {WAY_B}.")
    print()
    print('Viewer quote: "Sable stamped a lunchbox CLAIMED, '
          'and the egg inside is still peeled."')
    print("Standing: episode 4 scored 78 points (304 points in "
          "total), ranked 83/785 after four episodes.")
    print("Entry text: "
          f"{len(ENTRY)} characters (limit 1000).")


if __name__ == "__main__":
    main()
