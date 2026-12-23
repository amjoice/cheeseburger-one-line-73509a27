import os

LINE = (
    "Toast soft plain bun; sear thin 45g beef patty 40s/side, salt+pepper; "
    "glossy American cheese, 2 crinkle pickles, diced onion, ketchup+mustard; "
    "wrap 30s, steamy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
