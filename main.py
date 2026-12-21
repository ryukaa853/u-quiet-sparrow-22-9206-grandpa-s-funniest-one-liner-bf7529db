"""Write Grandpa's funniest one-line text to /output/entry.txt.

Deterministic: no network, clock, or randomness. The line was picked by
a pairwise self-tournament of 16 candidates against the published judge
brief (believable grandpa voice, real laugh/twist, true-to-grandpa
warmth, freshness, every word earning its place). It beat the
runner-up aphorism about lying about cake because it is a concrete
scene instead: an explicit "Grandpa here" texting voice, a small
conspiracy of favoritism (the hidden pie slice), and a final twist
about the peas that reframes the hiding place as the safest spot in
the fridge. No tech-confusion or caps-lock cliche.
"""

import os

ENTRY = (
    "Hi sweetheart, Grandpa here. I told your cousins the pie was gone "
    "and hid your slice behind the peas. Nobody in this family has "
    "ever looked there on purpose."
)


def validate_entry(text: str) -> None:
    """Fail loudly here rather than silently scoring 0 at the gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text or "\t" in text or text != text.strip() or not text.strip():
        raise ValueError("entry must be exactly one line, no tabs or edge whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


validate_entry(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
