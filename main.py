"""One-sentence bus excuse entry for make.fun.

The bus itself apologises for sailing past the stop: a regular
passenger ringing twice, a delivery truck filling the mirror, and a
green wave it could not afford to lose. Writes the single sentence
to /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

LINE = (
    "Sorry, I saw you waving, but Auntie Chen had rung twice for the "
    "market, the bakery truck filled my mirror, and braking would "
    "have cost me the 7:42 green wave and made forty riders late."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    # Exactly one sentence: a single full stop, at the very end,
    # and no other sentence-ending punctuation anywhere.
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert "!" not in LINE and "?" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
