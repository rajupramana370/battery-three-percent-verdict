"""Write a one-line verdict from a phone battery at 3% to /output/entry.txt."""

import os

LINE = "At 3%, my verdict: you saved 47 recipes, ordered the same noodles, and called it spontaneity — I'm not dying, I'm disappointed."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert len(LINE.split()) <= 25, f"line must be at most 25 words, got {len(LINE.split())}"
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
