"""Scarf-first inspired-by perfume: fabric holds the warm base all day."""

TITLE = "Scarf-First Citrus Rose Perfume, 20 ml"
INTRO = (
    "Inspired by Coco Mademoiselle's public notes, not its formula. "
    "Fabric holds the base for a softer trail."
)
NEED = (
    "Need: 20 ml spray bottle, pipette, 16 ml perfumer's alcohol "
    "(or 190-proof vodka), 2 ml distilled water, fragrance oils below."
)

STEPS = (
    "1 Base in bottle: 3 drops patchouli, 2 vetiver, 3 vanilla, "
    "4 white musk. "
    "2 Heart: 5 May rose, 4 jasmine, 3 lychee. "
    "3 Top: 6 Sicilian orange, 5 bergamot (bergaptene-free). "
    "Add alcohol and water, shake 20 seconds. "
    "Rest capped 48 hours in the dark, shaking daily."
)
USE = (
    "Mist scarf or coat lining twice from 25 cm; dry 5 minutes. "
    "Citrus first, rose-jasmine-lychee next, warm musk last."
)

SAFETY = (
    "Test a hidden corner; silk/white may stain. Keep from flame/eyes; "
    "stop if itchy. Too sweet? Next: -2 lychee, +2 bergamot."
)

ENTRY = "\n".join((TITLE, INTRO, NEED, STEPS, USE, SAFETY))


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
