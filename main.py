import os

TEXT = (
    "Sorry I'm late — my neighbour's toddler staged a shoe protest in "
    "the hallway, and as a witness I was legally required to applaud."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
