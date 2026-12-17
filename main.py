import os

# Midnight-text voice: lowercase opener, deadpan short beats, then the
# rotisserie image lands before the flat sign-off — timing over explanation.
ENTRY = "hey. it's midnight and you've flipped me 14 times. I am one pillow, not a rotisserie. the cold side retired at 11. sleep."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
