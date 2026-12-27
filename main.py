"""Print the RetainageRadar pitch exchange, exactly as the investor returned it."""

from pathlib import Path


def load_exchange() -> str:
    entry_file = Path(__file__).with_name("entry.txt")
    return entry_file.read_text(encoding="utf-8").strip()


def main() -> None:
    exchange = load_exchange()
    assert len(exchange) <= 1000, "whole exchange must stay within 1000 characters"
    print(exchange)


if __name__ == "__main__":
    main()
