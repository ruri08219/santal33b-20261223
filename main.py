"""Kitchen Perfumery: inspired-by Santal 33 formula entry writer."""

import os

ENTRY = """Santal 33, kitchen-bench version - 10.00 g concentrate (weights sum to 10.00 g)
Top: cardamom essential oil 0.30 g; violet leaf absolute (10% in DPG) 0.20 g.
Heart: orris butter 0.20 g; alpha-isomethyl ionone 0.70 g.
Base: sandalwood oil 3.20 g; amyris oil 1.30 g; Virginia cedarwood oil 1.00 g; Iso E Super 1.50 g; ethylene brassylate musk 0.80 g; ambroxan 0.30 g; labdanum absolute 0.25 g; birch tar (10% in DPG) 0.20 g; vanillin 0.05 g.
Method: weigh the base into amber glass; warm gently in a water bath until ambroxan and vanillin dissolve. Stir in heart, then top. Add 40.00 g perfumer's alcohol (20% parfum). Seal, macerate dark 3-4 weeks, shaking daily week one; rest 48 hours, paper-filter into a spray bottle. Creamy sandalwood leads; cardamom sparkles over powdery iris-violet; dry-down is soft leather-musk.
Patch test: one spray, inner elbow, wait 24 hours; do not wear if redness or itching appears. Birch tar is pre-diluted; keep off broken skin, out of eyes.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
