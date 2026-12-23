"""Write the elevator's one-line excuse to entry.txt in the output dir.

The line is the elevator itself, first person, explaining why it
stopped between floors 7 and 8: a petty, itemised grudge against
floor 8, with the real wound saved for the final words.
"""

import os

LINE = (
    "I stopped between 7 and 8 because 8 owes me an apology for the "
    "dripping umbrella, the stroller wheel, and calling me 'the slow one.'"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    # The winning line is 132 characters, comfortably inside the cap,
    # one line, first person, no quotes around the whole line.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert LINE.startswith("I "), "the elevator speaks for itself"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
