"""Emit the scene-locked Milo animation formula as entry.txt."""

import os
from pathlib import Path

HEADING = "MILO FORMULA — SCENE-LOCKED"

CHARACTER_LOCK = (
    "LOCK (verbatim every scene): Milo, small orange tabby, #E8862E fur, "
    "cream chest, white paws, amber eyes, pink nose, striped tail, "
    "head 1/3 body; seed 4821, ref MILO_REF.png."
)

SCENE_TEMPLATE = (
    "TEMPLATE: [LOCK]+Scene:[action+place]+Camera:[shot/lens/move]"
    "+Light:[source+colour]+Sound:[rain/hum]+Motion:[pace]."
)

SCENE_BEATS = (
    "S1 Rainy street: Milo under awning, wide 35mm, blue-grey rain, "
    "distant lantern glow. S2 Alley: Milo follows lantern, dolly-in, "
    "wet cobbles mirror amber. S3 Lantern shop: Milo touches lantern, "
    "close-up, warm 3200K glow. S4 Lantern lit: light blooms, orbit, "
    "rain softens. S5 Home: Milo carries lantern, crane-up, gold glow "
    "vs blue night."
)

SOUND_DESIGN = (
    "SOUND: rain loop -18dB all scenes; lantern hum 220Hz sine -24dB; "
    "piano C-Am-F-G 72bpm; no dialogue, one mew S3."
)

PRODUCTION_FLOW = (
    "WORKFLOW: board>lock>gen 16:9 24fps CFG7 40 steps seed 4821>"
    "upscale>teal-amber LUT>mix>QC: same cat every frame or regen."
)

VISUAL_LOOK = (
    "LOOK: amber #FFB347 key vs blue #2B4A6F night; 35mm, slow moves, "
    "no mid-gesture cuts."
)

ORDERED_BLOCKS = (
    HEADING,
    CHARACTER_LOCK,
    SCENE_TEMPLATE,
    SCENE_BEATS,
    SOUND_DESIGN,
    PRODUCTION_FLOW,
    VISUAL_LOOK,
)


def assemble_formula():
    """Join the named blocks, one per line, and sanity-check the length."""
    formula = "\n".join(ORDERED_BLOCKS)
    if not 1 <= len(formula) <= 1000:
        raise ValueError(f"formula length {len(formula)} outside 1..1000")
    return formula


def resolve_output_dir():
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, else fall back to /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main():
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(
        assemble_formula() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
