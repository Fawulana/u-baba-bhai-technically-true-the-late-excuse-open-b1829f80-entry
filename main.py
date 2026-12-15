"""Write one technically true excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 my car keys were in yesterday's jeans, "
    "inside the washing machine, which had just locked."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable (e.g. dev machine).
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
