# SPDX-License-Identifier: 0BSD
"""Write the Libre-inspired kitchen perfume recipe to /output/entry.txt.

Intent: a beginner-weighable 30.00 g lab sheet — lavender in two registers,
ambroxan standing in for ambergris, hedione/Iso E Super as quiet scaffolding.
"""

import os

ENTRY = """Libre-inspired, original interpretation—not proprietary formula. 30.00g, 20% oils (6.00g)+perfumer's alcohol 24.00g.
TOP lavender oil 0.90g, mandarin oil 0.60g, blackcurrant bud abs.10% 0.20g, petitgrain oil 0.30g.
HEART lavender abs. 0.60g, orange blossom abs.10% 0.45g, jasmine abs.10% 0.45g.
BASE ethylene brassylate musk 0.90g, vanilla abs.10% 0.30g, cedarwood oil 0.30g, ambroxan 0.20g (safe ambergris interpretation).
SUPPORT hedione 0.50g, Iso E Super 0.30g.
Weigh base/support/heart/top in clean glass vial, swirl 2m, add alcohol, cap/shake. Macerate dark/cool 14d, gently shake daily, rest 48h, bottle+name/date label. Too sharp? +0.10g hedione, -0.10g petitgrain next batch.
Patch test inside elbow 24h; stop if irritation. Follow IFRA limits."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
