"""Print and save one funny, realistic prediction about life in 2030."""

import os

LINE = (
    "By 2030, I'll send my AI assistant to the meeting to save time, "
    "and it'll return with perfect notes and three action items — "
    "every one assigned to me."
)


def main() -> None:
    """Write the prediction where the grader expects it, and print it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
