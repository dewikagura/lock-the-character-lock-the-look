#!/usr/bin/env python3
"""Lock the Character, Lock the Look — entry writer.

Writes the locked-spec AI video formula to /output/entry.txt.
Gate: 1-1000 characters, UTF-8.
"""
import os

ENTRY = """LOCKED SPEC — paste verbatim every shot; change only [ACTION]/[SETTING]/[LINE].
ANCHORS (never paraphrase): Mara Voss, 34F, 6.5 heads tall, oval face, 8mm left-brow scar, copper jaw bob #B5522A, teal eyes #1F6F6B, olive skin #C68B59, charcoal coat #2B2F36, brass compass pendant, red scarf #A31621.
LOCKS: seed 48151623; character-ref weight 0.85, style 0.55, CFG 7.5; wardrobe/props frozen; last frame of shot N = first frame of N+1.
SHOT: "Mara Voss [ANCHORS], [ACTION], [SETTING], 35mm, eye-level medium shot, slow push-in 10%, soft key 45° left, teal/amber palette. Negative: extra people, face morph, outfit change, text."
VOICE: alto 165Hz, 145wpm, slight rasp; record [LINE] first, lip-sync offset ≤40ms, ambience bed −24dB under dialogue, whoosh only on cuts.
FINISH: generate 720p/24fps → interpolate 48fps → upscale 1080p, deflicker on; export H.264, 12Mbps.
QC: face ≥90% ref match, scar/pendant/scarf visible, hair hex ±10%; fail = regenerate same seed, never edit anchors."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
