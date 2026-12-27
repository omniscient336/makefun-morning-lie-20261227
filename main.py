"""One sentence: the lie you tell yourself every morning.

Revised after a local run: the raccoon-expert ending beat the breakfast
draft because the specific minutes make the lie recognizable.
"""

import os

LINE = "One scroll to wake my brain, I say, emerging 38 minutes later an expert on raccoons."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
