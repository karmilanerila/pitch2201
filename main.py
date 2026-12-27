"""Write the one-line ramen recipe entry."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = "Whisk 20g miso, 1 tbsp tahini, 1 tsp ginger into 450ml hot chicken broth; add 120g noodles boiled 90 seconds, a 6½-minute egg, scallions, chili crisp and lemon zest—tahini makes it silk, no cream."


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 200
    assert "\n" not in entry and "\r" not in entry


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
