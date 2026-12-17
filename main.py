import os

ENTRY = """Velvet Espresso Vanilla Simmer
Room-only scent; lasts 2-3 hours.
Ingredients: 750 ml water; 2 tbsp dark-roast coffee beans, cracked; 1 vanilla pod, split and scraped; 1 tsp cocoa powder; 2 tsp dark brown sugar; 1 cinnamon stick; 2 cardamom pods, cracked; 1 strip orange peel; 1 pitted date, halved; pinch of salt.
1. Toast coffee, cinnamon and cardamom in a dry pan on medium-low for 90 seconds, shaking often, until fragrant, not smoking.
2. Add water, cocoa, sugar, orange, date and salt. Keep at a bare simmer, steaming not boiling, uncovered 15 minutes.
3. Add vanilla pod and seeds; simmer 10 minutes more. Top up with 100 ml hot water every 30 minutes; never boil dry or leave unattended.
Scent: espresso crema in vanilla-bean custard, with cacao, amber sugar, spice and bright orange.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
