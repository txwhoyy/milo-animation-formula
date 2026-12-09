#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern: scene-locked animation formula.

Writes one dense, self-contained prompt formula to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

# Locked character description, repeated word-for-word in every scene.
MILO = (
    "Milo, orange tabby, white chest patch, green eyes, "
    "3:4 head-body, amber-striped tail, pink nose"
)

FORMULA = (
    "MILO FORMULA: "
    "CHARACTER LOCK, repeat verbatim every scene: " + MILO + ". "
    "S1 FIRST RAINY STREET: " + MILO + ", pads a wet cobbled lane at dusk, "
    "neon in puddles. "
    "S2 FINDS THE LANTERN: " + MILO + ", noses a brass lantern glowing "
    "under a dripping awning. "
    "S3 THE LANTERN'S GLOW: " + MILO + ", sits under the lantern as warm "
    "light fills the rain. "
    "SOUND LOCK: drizzle bed -18 dB, lantern hum A3 220 Hz drone, "
    "piano D minor, no dialogue, whisper narration in S3 only. "
    "WORKFLOW: seed 4177, 24 fps, 1920x1080, Gen-4 image-to-video, "
    "5 s per scene, 35mm, slow 12% push-in, denoise 0.35, "
    "ProRes 422, teal shadows, amber highlights, export H.264."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
