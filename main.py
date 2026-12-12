"""Write the one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "★☆☆☆☆ Third night running, your sleepwalker boiled me at 2:47 "
    "over an essay due at nine and left me half-eaten in the sink. "
    "I'm not dinner; I'm evidence your subconscious wants a divorce."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
