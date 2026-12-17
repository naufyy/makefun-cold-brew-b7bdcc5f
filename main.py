"""The Breadcrumb Grind — a short cold-brew recipe entry."""

import os

ENTRY = (
    "Grind 100g coffee coarse as breadcrumbs; add 800g cold water and 0.5g salt, "
    "stir once in a jar. Steep 15h, paper-filter, no squeezing. "
    "Dilute 1:2; salt cuts bitterness."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
