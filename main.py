#!/usr/bin/env python3
"""Write the locked-face image formula to /output/entry.txt.

Deterministic and stdlib only: the same 995-character entry every run,
stale files cleared from the output directory first.
"""
import os

ENTRY = (
    "FACE LOCK: Mara Venn,34, long oval/high cheekbones/narrow jaw; "
    "deep-set grey-green eyes one eye-width apart; straight low brows, "
    "narrow nose, fuller lower lip; mole under left outer eye; nose "
    "freckles; centre-part black collarbone hair, skin texture. No "
    "beautify/de-age/smooth.\n"
    "STYLE+LIGHT: matte gouache, dry-brush grain; palette "
    "indigo/ochre/bone/oxblood; warm 3200K key camera-left 45°, indigo "
    "fill right 1/3, ochre rim hair/shoulder; no neon/gloss/photo.\n"
    "TEMPLATE (change {slots} only; swap FACE to reuse): "
    "Mara[FACE]+[STYLE+LIGHT] {scene=tram stop} {pose=3/4, eyes to "
    "camera} {wardrobe=oxblood coat} {camera=50mm eye-level medium}.\n"
    "MARA x3: 1 tram stop/oxblood coat/ticket; 2 night-market/indigo "
    "apron/handing bag; 3 rooftop garden/bone shirt/watering herbs. "
    "Same mole/brows/nose/mouth/palette/left key.\n"
    "CHECK pass/fail (fail=rerun, {slots} only): mole side+place exact; "
    "eye spacing/brows/nose/mouth/hairline match; key left+rim; 4 "
    "colours only; hands 5 fingers; no people/text/age change.\n"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for stale in os.listdir(out):
        path = os.path.join(out, stale)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
