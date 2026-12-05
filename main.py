import os

# A single headline for the day the last exchange turned out the lights.
HEADLINE = "Last Crypto Exchange Closes; Seed Phrases Finally Safe From Hackers and Their Owners"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
