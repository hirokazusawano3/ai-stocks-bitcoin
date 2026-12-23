import os

ENTRY = (
    "Bitcoin wins the next 12 months: AI stocks must beat earnings every "
    "quarter, while Bitcoin only has to survive them — and it has survived 16 years of obituaries."
)


# Construction notes (ai-stocks-bitcoin):
# - Candidates drafted (5): AI stocks on earnings growth, Bitcoin on
#   scarcity, AI on agents buying, Bitcoin on ETF flows, hedge (rejected:
#   the brief requires committing to a side). Pairwise against the brief
#   (conviction first, then clarity and memorable phrasing) the survival
#   asymmetry won: one side must perform quarterly, the other must merely
#   not die.
# - Hinge: "survive" — first a low bar, by the last clause a 16-year track
#   record; "obituaries" is the memorable final word, conclusion unstated.
MAX_CHARS = 180


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
