"""One Line, One Whole Story - rebuild entry.

Prints a single line: a complete tiny story with a character, a turn,
and an ending that reframes the opening image.
"""

STORY = (
    "For ten years Dad left the porch light on for my brother, who ran "
    "away at sixteen; the night he came home carrying his own son, Dad "
    "switched it off and finally slept."
)


def story_line() -> str:
    """Return the one-line story, kept inside the 240 character gate."""
    assert 1 <= len(STORY) <= 240
    return STORY


def main() -> None:
    print(story_line())


if __name__ == "__main__":
    main()
