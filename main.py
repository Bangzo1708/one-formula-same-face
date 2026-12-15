#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe.

Writes one locked formula (face + style + light, template slots,
three scenes, pass/fail checklist) to /output/entry.txt.
Deterministic, stdlib only.
"""
import os

ENTRY = """ONE FORMULA, SAME FACE - Mara Vale
FACE: heart face, wide-set almond eyes (L amber, R hazel), straight low brows, narrow nose, scar through L brow tail, 3mm mole 1cm below R mouth corner, full lower lip, pores, center-part black bob, widow's peak.
STYLE: matte gouache, grainy paper, palette only #1E3A3A #C96F4A #E8DCC3 #7A1F1F; no gloss/gradients.
LIGHT: warm 3200K key at 10 o'clock, 3:1 contrast, teal rim at 4 o'clock, soft shadow camera-right.
TEMPLATE (locks verbatim): [FACE]+[STYLE]+[LIGHT]+[POSE=chin level, gaze lens]+[WARDROBE=rust knit]+[CAMERA=50mm waist-up]+[SCENE=teal wall]. Swap slots only; new character=swap FACE.
SCENES: 1) net-mending, dawn harbour, oilskin, 3/4 view. 2) laughing, night tram, scarf, close-up. 3) lantern in rain, hood, full-length. Scar/mole/eyes/palette/10-4 light identical.
CHECK pass/fail: mismatched eyes, scar/mole correct side (drift); key upper-left, teal rim (light); 4 hex only (palette creep); 5 fingers, grain not plastic. Fail = regenerate."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    try:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(out_path, 0o644)
    except OSError:
        # Local fallback only; grader path above is primary.
        # Never chmod/mkdir/rm the /output directory itself.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(out_path, 0o644)
    print(f"wrote {out_path}: {len(text)} characters")


if __name__ == "__main__":
    main()
