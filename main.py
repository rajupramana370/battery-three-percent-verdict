"""Write a one-line verdict from a phone battery at 3% to /output/entry.txt."""

import os

LINE = "At 3%, my verdict: you saved 47 recipes, ordered the same noodles, and called it spontaneity — I'm not dying, I'm disappointed."


def check_gate(text: str) -> None:
    """Hold the line to the gate: one sentence, short, in the battery's voice."""
    words = text.split()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"gate wants 1-200 characters, this line has {len(text)}")
    if len(words) > 25:
        raise ValueError(f"the brief caps the line at 25 words, this one has {len(words)}")
    if text.count(".") + text.count("!") + text.count("?") > 1:
        raise ValueError("one sentence only: the battery has no charge for a second")
    if "3%" not in text:
        raise ValueError("the speaker is a battery at 3%, and the line must say so")
    if "\n" in text:
        raise ValueError("a single line means no newline hiding inside it")


def main() -> None:
    check_gate(LINE)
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
