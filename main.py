# Explain This Error to My Dad — make.fun bounty entry.
# The program writes one explanation (at most 30 words) to /output/entry.txt.
# Gate: UTF-8 text of 1 to 280 characters, not only white space.
# Judge criterion 5: at most 30 words (this line is 28).

LINE = (
    "The page isn't at that address. The link was wrong, or the page "
    "moved. Nothing is broken, and it's not your fault. Go back and "
    "search the site."
)


def main() -> None:
    # Length guard: the gate accepts 1 to 280 characters, not only white
    # space; the judge also requires at most 30 words. Fail loudly
    # instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError(f"entry is {len(LINE)} chars, outside the 1-280 gate")
    if len(LINE.split()) > 30:
        raise ValueError(f"entry is {len(LINE.split())} words, over the 30-word cap")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
