#!/usr/bin/env python3
"""Write one reusable AI image formula (face + style + light lock) to entry.txt.

Deterministic, standard library only. Output directory comes from
$MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

ENTRY = """SAME-FACE: paste LOCK verbatim; edit {slots} only.
FACE Mara Voss,34: long-oval,high cheekbones,square-soft jaw; wide-set almond hazel eyes,left gold fleck; straight low brows; narrow nose,left bump; thin-upper/full-lower lip; moles R-cheek,L-jaw,chin; olive pores; centre-part bob,widow's peak,silver L-streak.
STYLE+LIGHT: matte gouache,grain,no gloss/3D; only teal#14555A ochre#D99A2B cream#F3E9D2 ink#1C1A17; warm3200K key left45°,soft-shadow,teal rim right,low contrast.
TEMPLATE [LOCKS]+{SCENE=tram stop}{POSE=¾-turn,gaze lens}{WARDROBE=ochre trench}{CAMERA=50mm waist-up}; NO new face/filter/moles/hair-colour change/plastic skin/right light.
SCENES same Mara:1 dawn tram stop,trench.2 night market,teal awning,cup,profile laugh—moles/bump/streak read.3 noon greenhouse,cream shirt,seedlings,front gaze.
REUSE swap FACE only; locks frozen mid-set.
CHECK ✗=reroll:□3 moles+fleck+streak □eyes/brows/nose/lips=Mara □warm-left/teal-rim-right □4 colours,no creep □grain+pores,5 fingers,peak."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
