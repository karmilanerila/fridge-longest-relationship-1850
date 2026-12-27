import os

ENTRY = (
    "I kept your sourdough starter, your breakup ice cream, and one "
    "half-lemon alive through two moves \u2014 congratulations, "
    "I'm your longest relationship."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
