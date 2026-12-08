"""Scene-Locked: The Milo Animation Formula.

Writes the animation formula as one text file (entry.txt) that a studio
can hand to a text-to-video model and follow scene by scene.
Pure Python standard library only.
"""

import os

ENTRY_TEXT = (
    "MILO LOCK - orange tabby, amber eyes, white chest blaze, 3 dark "
    "stripes on left ear, pink nose, white tail tip; same cat every "
    "scene. PALETTE: teal-blue rain, warm amber lantern light, wet slate "
    "street. SOUND: steady rain patter, soft paw taps, low lantern hum, "
    "gentle music-box theme. S1: Milo under a dripping awning, camera low "
    "at paw level. S2: he follows a flicker down the alley, ears "
    "forward, rain patter rising. S3: lantern found on a crate, gold glow "
    "spilling across wet cobbles. S4: he nudges it upright; light blooms, "
    "rain slows, hum swells. S5: lantern lights the street; Milo sits in "
    "the glow, tail curled, eyes half closed. S6: wide dawn shot, lantern "
    "still burning, Milo asleep beside it. WORKFLOW: image-to-video from "
    "one locked reference still (Kling 2.1); seed 42 fixed, CFG 7, "
    "24 fps, 5 s per scene, 16:9; Topaz 2x upscale, teal-amber LUT grade. "
    "CHECK: stripes, eyes, nose, palette, rain and hum identical every "
    "scene; re-render any drift."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
