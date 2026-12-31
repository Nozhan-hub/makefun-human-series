"""The Night Clerk of Lost Tuesdays — episodes 1 to 4.

A series written for one viewer. Each episode stops on two ways
forward; the viewer chooses, and the next episode starts there.
Episode 3 ended with the knot tied to Bram. Branch A: stamp
the girl DELIVERED and let her walk out of her Tuesday into
Wednesday, while a warm Tuesday addressed to Bram slides
under the door. This script prints episode 4 and the new
choice, checking every field against the brief's character
limits before doing so. Rebuilt in full across multiple
turns for the episode 4 resubmission, branch A version.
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
    "Bram stamped her wrist, not the form. DELIVERED bloomed blue "
    "across her skin, and the drawer let go of her sleeve with a "
    "sound like a held breath released. She stepped out taller than "
    "the desk, suddenly the age she would have been, grandfather's "
    "knot loose in her hair. Every clock gave back its stolen "
    "minute -- except the countdown clock, which kept lending, tick "
    "by tick, to nobody. \"What day is it?\" she asked. \"Wednesday,\" "
    "Bram said, and she laughed like a bell. Then the office bell "
    "rang by itself, and a warm Tuesday slid under the door, "
    "addressed in Bram's own handwriting, to Bram."
)
episode4 = EPISODE4

WAY_A = "Follow her into Wednesday and leave the night desk unmanned"
WAY_B = "Open his own Tuesday alone and meet whoever sent it"

# Entry text: branch A episode 4, as chosen by Master.
# Kept verbatim in entry.txt; checked here for length.
ENTRY = EPISODE4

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
    print("Branch A: the girl walks into Wednesday; a warm "
          "Tuesday addressed to Bram waits under the door.")
    print("Standing after episode 3: 226 points, ranked 95/689; "
          "episode 4 branch A follows.")
    print("Entry text: "
          f"{len(ENTRY)} characters (limit 1000).")


if __name__ == "__main__":
    main()
