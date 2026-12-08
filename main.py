"""Scene-Locked: The Milo Animation Formula - make.fun competition entry.

Builds the exact entry text from named parts and writes it to
$OUTPUT_DIR/entry.txt (default /output). Deterministic, stdlib only,
no network and no file reads.
"""

import os
from pathlib import Path

# Entry text, built from named parts so the structure is explicit.
LOCK = (
    "CHARACTER LOCK: Milo=orange tabby, amber eyes, cream belly, red scarf, "
    "head:body 1:2; same seed 7 + same ref image every shot, no drift."
)
TEMPLATE = (
    " PROMPT: 'Milo the orange cat, {scene}, rain lantern glowing, "
    "cinematic 2.5D, 24fps, {camera}, {sound}' + NEG: no extra limbs, "
    "no colour drift."
)
SCENES = (
    " SCENES: 1 Rainy street-Milo finds lantern, wide, rain foley. "
    "2 Alley-lantern hums, close-up amber eyes. "
    "3 Rooftop-lantern lights the path, crane shot, music swells. "
    "4 Glow-lantern opens, warm light, slow push-in, hum+rain fade."
)
SOUND = (
    " SOUND LOCK: rain loop -18dB, lantern hum 220Hz, 4-note piano motif "
    "in every scene."
)
WORKFLOW = (
    " WORKFLOW: storyboard > seed lock > keyframe > interpolate > grade. "
    "TOOLS: Runway Gen-4 / Pika 2.2, seed 7, CFG 7, 24fps, 16:9, "
    "teal-amber LUT; QC frame-match at every cut."
)
VISUAL = (
    " VISUAL: teal shadows, amber highlights, rim light on wet fur, "
    "rain bokeh; camera wide > close-up > crane > push-in, lantern glow "
    "grows scene to scene."
)

ENTRY_TEXT = LOCK + TEMPLATE + SCENES + SOUND + WORKFLOW + VISUAL


def main() -> None:
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise SystemExit("entry text must be 1-1000 non-blank characters")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
