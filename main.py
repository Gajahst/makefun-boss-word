"""One Word for the Boss: writes exactly one word to /output/entry.txt."""
import os

# Draft candidates, scored against the judge brief in order
# (real boss word, funny alone, true, fresh, travels).
CANDIDATES = ["Seagull", "Circlebacker", "Micromanager"]
WORD = "Micromanager"  # the pick: Hermes's suggestion, chosen by the user


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
