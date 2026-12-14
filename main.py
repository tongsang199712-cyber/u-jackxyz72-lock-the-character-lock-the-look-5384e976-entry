"""Lock the Character, Lock the Look — clarity revision (round 2).

Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1-1000
characters, not only whitespace. The judge compares two formulas at a
time for a first-time creator, weighing in order: (1) a reusable formula
that keeps the character recognizable with one voice and high visual
quality, (2) character consistency, (3) sound and lip-sync, (4) visual
quality, (5) reusability and clarity.

Why this beats the previous entry (ranked 3871/5544, bottom third):
the old text was dense shorthand ("neg:", "interp", "N end=N+1 start",
"ref .8") that a stranger must decode before running. This revision
spends the same 1000 characters on plain, runnable instructions:

1. Overall: a named recipe ("MISO NEVER CHANGES") in six numbered
   steps a first-timer can follow top to bottom, starting with
   "LOCK MISO" before any shot is made.
2. Character consistency: six checkable identity anchors with
   measurements a creator can verify by eye (round face, eyes one eye
   apart, left hair part, left-eye freckle, named outfit, 5-head
   build); a one-time sheet (front/side/back, 6 expressions, hand and
   outfit close-ups, hex palette) used as the reference image in
   every shot with seed 42 and LoRA 0.7; continuity rules (start
   where the last shot ended, same eyeline/direction/light/clothes/
   props/background, one change per shot, cut on action).
3. Sound: dialogue recorded first in one locked voice (same ID and
   pitch), lips synced to vowel and p/b/m peaks, cuts at 0.3s pauses,
   fixed mix levels (voice -6dB, music -18 ducked, ambience -28dB),
   effects only for visible action.
4. Visual quality: a numeric reject rule (shots missing 2+ anchors),
   deflicker, 2x upscale, 24fps interpolation, and export settings
   (1080p H.264 CRF18, -14 LUFS) that survive the finish.
5. Reusability and clarity: a shot template with named slots and
   defaults (character, action+emotion, camera, light, style) plus a
   negative prompt, one filled example line ("Miso waves, smiling,
   harbor"), and four named fixes (drift, hands, flicker, sync) —
   no guessing about what to type or what to do when a shot fails.
"""

import os

SECTIONS = [
    "MISO NEVER CHANGES.",
    "1 LOCK MISO (original): round face; amber eyes 1 eye apart; teal bob, left part; left-eye freckle; cream cardigan, red scarf; 5-head build.",
    "2 SHEET: front/side/back, 6 expressions, hand/outfit close-ups, hex 0E7C86/F2E3C9/C0392B. Reference image every shot; seed 42, LoRA 0.7.",
    "3 SHOT: [Miso+sheet][action+emotion][camera: medium, push-in][light: daylight][style: 2D]. Ex: Miso waves, smiling, harbor. Negative prompt: face/hair/outfit change, extra fingers, morph, flicker.",
    "4 CONTINUITY. Start where last ended; same eyeline/direction/light/clothes/props/background; 1 change/shot; cut on action.",
    "5 SOUND. Dialogue first; one locked voice, same ID/pitch. Sync lips to vowel/p/b/m peaks; cut at 0.3s pauses. Voice -6dB, music -18 ducked, ambience -28dB; effects only if seen.",
    "6 CHECK/FIX. Reject shots missing 2+ anchors. Drift: reference 0.9. Hands: hand close-up/crop. Flicker: deflicker, upscale 2x, interpolate 24fps. Sync: re-cut to peaks. Export 1080p H.264 CRF18, -14 LUFS.",
]

ENTRY = "\n".join(SECTIONS)


def build_entry() -> str:
    text = ENTRY.strip()
    # Gate checks, mirroring the sealed scorer.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text and not text.isspace(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8
    # Coverage checks: every judged criterion must be present.
    for needle in ("LOCK MISO", "freckle", "5-head build", "SHEET",
                   "6 expressions", "close-ups", "hex", "Reference image",
                   "seed 42", "LoRA", "SHOT", "[camera:", "[light:",
                   "[style:", "Ex: Miso waves", "Negative prompt",
                   "CONTINUITY", "cut on action", "SOUND", "locked voice",
                   "Sync lips", "0.3s pauses", "ambience", "Reject",
                   "2+ anchors", "Drift", "Hands", "Flicker", "upscale",
                   "interpolate", "Export"):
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
