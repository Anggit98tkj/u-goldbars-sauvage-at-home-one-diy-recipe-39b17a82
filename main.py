"""Sauvage at Home: One DIY Recipe.

Writes one original inspired-by DIY recipe for a Dior Sauvage style
scent to /output/entry.txt (UTF-8, 1-1000 characters).
"""

from pathlib import Path

ENTRY = (
    "Sauvage at Home: Inspired-by DIY (not Dior's formula)\n"
    "Top: Calabrian bergamot 12 drops. Heart: lavender 8 drops, "
    "Sichuan pepper 4 drops, pink pepper 2 drops, star anise 2 drops. "
    "Base: ambroxan 10% solution 6 drops, vanilla absolute 4 drops.\n"
    "1. Mix base first: ambroxan and vanilla in a 10 ml amber glass "
    "bottle, swirl 30 seconds.\n"
    "2. Add heart oils (lavender, both peppers, star anise), then "
    "bergamot last so the fresh top stays bright.\n"
    "3. Macerate concentrate 14 days in a cool dark place, shake gently "
    "every 2 days.\n"
    "4. Dilute: add 8 ml perfumer's alcohol (190 proof) to 2 ml "
    "concentrate for a 20% eau de parfum, 10 ml total. Rest 48 hours, "
    "then filter if cloudy.\n"
    "Safety: patch test diluted scent on inner arm, wait 24 hours. "
    "Alcohol is flammable: no flame, mix in ventilated room, keep away "
    "from eyes. Store upright, cool and dark, out of reach of children. "
    "Do not use undiluted oils on skin."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
