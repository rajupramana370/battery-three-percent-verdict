"""Write a one-line verdict from a phone battery at 3% to /output/entry.txt."""

import os

LINE = "At 3%, here is my verdict: you saved forty-seven recipes today, ordered the same noodles again, and called it being spontaneous — I am not dying, I am disappointed."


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
