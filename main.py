"""Lock the Character, Lock the Look — improvement revision.

Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1-1000
characters, not only whitespace. The judge compares formulas pairwise on
character consistency, sound and lip-sync, visual quality, reusability and
clarity. This revision strengthens the previous entry with a checkable
identity marker (freckle) and hex palette, poses on the sheet, an emotion
slot and morph guard in the shot template, explicit transition rules,
dialogue timing and mix levels, a numeric QC reject rule (2+ missing
anchors), and hands/voice-drift fixes — all as defaults another creator
can run end to end.
"""

import os

SECTIONS = [
    "LOCK—Miso (original): teal bob, amber eyes, freckle, cream cardigan, red scarf. [slots]=reuse.",
    "1 SHEET: 3 views+poses, 6 expressions, hand/outfit close-ups; ref+hex 0E7C86/F2E3C9/C0392B all shots, no redraws.",
    "Anchors: face+freckle, hair part/color, eyes, outfit, palette, 5-head build. Lock seed 42/model/LoRA .7/ref .8; same wardrobe/props/plates.",
    "2 SHOT:'[ref+anchors][action+emotion][size+move][light][style][plate]'; neg:'face/hair/outfit change,extra fingers,morph,flicker'.",
    "Continuity: N end=N+1 start; match eyeline/dir/light; 1 change/shot; cut on action, dissolve=skip.",
    "3 SOUND: 1 locked voice ID/pitch/speed; dialogue first, cut on .3s pauses, lip-sync to vowel/plosive peaks; voice -6dB, music -18dB ducked, ambience -28dB, SFX=action.",
    "4 QC/FINISH: reject 2+ missing anchors; deflicker, inpaint, upscale 2x, interp 24fps, H.264 1080p CRF18, -14 LUFS.",
    "5 FIX: drift→ref .9, motion↓; outfit→restate anchors; hands→hand ref/crop; flicker→deflicker; sync→re-cut peaks; voice→re-render ID/seed.",
]

ENTRY = " ".join(SECTIONS)


def build_entry() -> str:
    text = ENTRY.strip()
    # Gate checks, mirroring the sealed scorer.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text and not text.isspace(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8
    # Coverage checks: every judged criterion must be present.
    for needle in ("SHEET", "Anchors", "freckle", "hex", "seed", "SHOT",
                   "neg:", "Continuity", "SOUND", "lip-sync", "FINISH",
                   "reject", "upscale", "FIX"):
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
