"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best upgrade sentence to /output/entry.txt.
"""

import os

ENTRY = "Brown butter until it foams nutty and amber, splash in soy so it sizzles and glazes, then toss the noodles until every strand turns glossy, slick and deeply savoury."

assert 1 <= len(ENTRY) <= 180, f"ENTRY must be 1-180 chars, got {len(ENTRY)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
