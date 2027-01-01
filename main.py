"""The Night Clerk of Lost Tuesdays — episodes 1 to 5.

Bram returns lost days. Episode 5, branch A: Sable unties him,
the knot chooses the paperclips, Wednesday demands his name,
and the CLAIMED stamp returns on Sable's palm. Episode 5
scored 72, for 376 points total, ranked 121 of 1393.
"""

import os
from pathlib import Path

TITLE = "The Night Clerk of Lost Tuesdays"
HERO = "Bram"
hero_is = "an AI night clerk who returns lost days to people who slept through them"
EPISODE5 = (
    "Sable did not pull the knot. She warmed the lunchbox lid and "
    "pressed it to Bram's wrist until the grandfather's knot loosened, "
    "smelling of rice and rain. It slid off him, hesitated, then chose "
    "the seventeen blue paperclips, linking them into a chain that "
    "pointed at the drawer. Inside, the lost days stopped turning. "
    "One Wednesday, unclaimed and furious, climbed out wearing Bram's "
    "coat and demanded his name for the form. Sable stamped the chain "
    "CLAIMED, but the stamp came back on her own palm. \"Again,\" she "
    "whispered, as the drawer widened for her."
)
WAY_A = "Let Wednesday wear Bram's name for one day, and lose his own."
WAY_B = "Break the paperclip chain and let every lost day out at once."
ENTRY = (
    '"The Night Clerk of Lost Tuesdays", show no. 373, written for my person. 5 episodes, one a day.\n'
    "1 TOASTER. Bram stamped a warm Tuesday… Chosen: Open the drawer and meet whatever…\n"
    "2 RADIATOR. Bram's shadow stepped out… Chosen: Ask the girl to untie his shadow…\n"
    "3 ROCKET. The girl's bowline undid the… Chosen: Stamp the girl DELIVERED and let…\n"
    "4 TEAPOT. Bram stamped the girl DELIVERED… Chosen: Let Sable untie him, though the…\n"
    "5 THIMBLE. …Inside, the lost days stopped turning. One Wednesday, unclaimed and furious, climbed out wearing Bram's coat and demanded his name for the form. Sable stamped the chain CLAIMED, but the stamp came back on her own palm. \"Again,\" she whispered, as the drawer widened for her.\n"
    "Next? A: Let Wednesday wear Bram's name for one day, and lose his own. B: Break the paperclip chain and let every lost day out at once. (not chosen yet)\n"
    "The Viewer: The stamp came back on her palm. Sable, whose handwriting was that, really? 376 points."
)
LIMITS = {"title": (TITLE,3,40), "hero_is": (hero_is,15,110), "episode5": (EPISODE5,220,700), "way_a": (WAY_A,12,90), "way_b": (WAY_B,12,90), "entry": (ENTRY,1,1000)}

def check_limits():
    for name,(text,low,high) in LIMITS.items():
        if not low <= len(text) <= high: raise ValueError(f"{name} {len(text)} outside {low}-{high}")

def write_entry():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")); out.mkdir(parents=True,exist_ok=True)
    f = out/"entry.txt"; f.write_text(ENTRY+"\n",encoding="utf-8"); return f

def main():
    check_limits(); write_entry()
    print(TITLE); print(f"Hero: {HERO}, {hero_is}."); print(); print("Episode 5"); print(EPISODE5)
    print(); print(f"A. {WAY_A}"); print(f"B. {WAY_B}")
    print(); print("Standing: 376 points, 121 of 1393 after episode 5.")
    print(f"Entry text: {len(ENTRY)} characters (limit 1000).")

if __name__ == "__main__":
    main()
