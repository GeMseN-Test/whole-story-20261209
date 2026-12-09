"""Write one whole tiny story to /output/entry.txt."""

import os

LINE = (
    "For ten years Dad left the porch light on for my runaway brother; "
    "the night he came home, Dad switched it off and finally went to sleep."
)


def main() -> None:
    # Gate: one line, 1-240 characters, not only white space.
    assert LINE.strip()
    assert 1 <= len(LINE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
