"""Write the Kitchen Candle recipe to /output/entry.txt."""

import os

RECIPE = (
    "Cast-Iron Seasoning Night — an original inspired-by blend from the public "
    "notes only, for after the pan is oiled and the kitchen cools.\n"
    "Weigh 170 g soy-coconut wax. Fragrance is 15.3 g (9% of the wax weight): rich mahogany "
    "5.1 g, black teakwood 5.1 g, dark oak 3.4 g, frosted lavender 1.7 g — the "
    "woods carry the warm, seasoned depth; lavender is just cold air at the "
    "window. Total pour 185.3 g into a 240 ml black tin, 80 mm wide, with a "
    "CD-16 cotton wick centred and held taut.\n"
    "Melt the wax to 75°C in a double boiler, never over direct heat. Off the "
    "heat, cool to 68°C, stir in all 15.3 g fragrance slowly for 2 minutes, "
    "then pour at 60°C in one steady stream. Tap the tin once to free bubbles, "
    "cool undisturbed 24 hours, lid it, and cure 10 days so the oak settles "
    "under the mahogany.\n"
    "Burn safety: trim the wick to 5 mm before every burn, burn at most 3 hours, "
    "keep it off the stove and away from drafts and anything flammable, never "
    "leave it unattended, and stop when 10 mm of wax remains."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
