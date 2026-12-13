"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line spoken by the fridge light to /output/entry.txt
and prints it to stdout.

The joke: Dad's labelled cheesecake, a whispered excuse, and a
toddler set up to take the blame at breakfast -- until the last
clause points out she cannot reach it, spell the label, or open
the fridge. The light is the only witness, and it has opinions.
"""

import os

LINE = (
    "3 a.m.: Dad's 'DO NOT TOUCH' cheesecake, you're whispering "
    "'just the frosting,' toddler gets blamed at breakfast "
    "\u2014 she can't reach, spell, or open me."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for required in ("3 a.m.", "cheesecake", "just the frosting",
                     "toddler gets blamed at breakfast",
                     "can't reach, spell, or open me"):
        if required not in text:
            raise ValueError("entry is missing %r" % required)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
