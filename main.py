"""The Fridge Texts at 3AM: one dry, observant line from the fridge.

Revision: splitting the comma splice into two sentences lets the
non-judgmental second half land as its own deadpan beat, and the
asserts now say why they fail.
"""
import os

LINE = "I saw you eat shredded cheese standing in my light. We don't have to talk about it."

def main():
    assert 1 <= len(LINE) <= 160, f"gate is 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(LINE)

if __name__ == "__main__":
    main()
