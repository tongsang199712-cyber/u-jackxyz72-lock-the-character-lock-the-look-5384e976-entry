"""Lock the Character, Lock the Look — post-open revision.

Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1-1000
characters, not only whitespace. The judge compares formulas pairwise on,
in order: on-subject reusable formula, character consistency, sound and
lip-sync, visual quality, reusability and clarity. This revision answers
each criterion with checkable defaults (seed, weights, dB levels, export
settings) instead of general advice, and names one original character so
the anchors are concrete.
"""

import os

SECTIONS = [
    "LOCK FORMULA—Miso (original): teal bob, amber eyes, cream cardigan, red scarf.",
    "1 SHEET ONCE: front/side/back + 6 expressions + outfit/hands close-ups; save ref.png+hex palette, reuse every shot.",
    "Anchors each prompt: face, hair cut+color, eyes, outfit, palette, proportions.",
    "Lock seed 42, model/version, LoRA/adapter 0.7 if available, ref weight 0.8; same wardrobe/props/background plates.",
    "2 SHOT: '[ref+anchors] [one action] [size+camera move] [lighting] [style] [plate]'; negative:'different face,hair/outfit change,extra fingers,flicker'.",
    "Continuity: end frame N=start N+1; match eyeline/direction; one change/shot.",
    "3 SOUND: one voice ID, pitch/speed locked; dialogue first, cut to pauses, lip-sync vowels/plosives; ambience -28dB, music -14dB ducked, SFX on visible action.",
    "4 FINISH: reject drift, deflicker, inpaint, upscale 2x, interpolate 24fps, H.264 1080p CRF18, -14 LUFS.",
    "5 FIX: drift→ref 0.9/motion down; outfit swap→restate anchors; flicker→deflicker/shorten; sync→re-cut to peaks.",
]

ENTRY = " ".join(SECTIONS)


def build_entry() -> str:
    text = ENTRY.strip()
    # Gate checks, mirroring the sealed scorer.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text and not text.isspace(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8
    # Coverage checks: every judged criterion must be present.
    for needle in ("SHEET", "Anchors", "seed", "SHOT", "negative", "Continuity",
                   "SOUND", "lip-sync", "FINISH", "upscale", "FIX"):
        assert needle in text, f"missing judged element: {needle}"
    return text


def write_entry(text: str) -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    return path


def main() -> None:
    text = build_entry()
    path = write_entry(text)
    print(text)
    print(f"chars={len(text)}/1000 -> {path}")


if __name__ == "__main__":
    main()
