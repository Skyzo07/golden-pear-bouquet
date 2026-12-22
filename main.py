import os

ENTRY = """Golden Pear Bouquet - a J'adore-inspired kitchen perfume (10 ml spray)
You need skin-safe fragrance oils (60 drops in all), a pipette, a clean 10 ml spray bottle and 7 ml perfumer's alcohol.
Top: pear 4, melon 3, magnolia 3, peach 3, mandarin 4, bergamot 5 drops.
Heart: jasmine 6, lily-of-the-valley 4, tuberose 4, freesia 3, rose 3, orchid 2, plum 2, violet 2 drops.
Base: musk 5, vanilla 3, cedar 2, blackberry 2 drops.
Bright pear and citrus open over creamy white flowers, settling into a soft musky-vanilla drydown.
Pour the alcohol in first, add the base drops, then the heart, then the top, swirling gently after each layer. Cap it, label it with the date, and macerate 14 days in a cool dark cupboard, shaking gently once a day.
Patch-test one spray on your inner elbow and wait 24 hours; do not use it if skin itches or reddens.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
