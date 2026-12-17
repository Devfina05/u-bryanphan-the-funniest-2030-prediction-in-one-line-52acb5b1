"""Write one funny, realistic one-line prediction about 2030.

The competition gate accepts UTF-8 text of 1 to 160 characters in
/output/entry.txt. This program writes a single wholesome line and
nothing else, so the entry stays tight, readable aloud, and valid.
"""

from pathlib import Path

# The joke pairs a plausible 2030 gadget with a timeless family habit:
# better cameras, same lovingly unhelpful framing. At 133 characters it
# leaves headroom under the 160-character cap while keeping the punch
# word, "ceiling", where a listener can picture it instantly.
PREDICTION = (
    "In 2030, Grandma will video-call from her smart glasses "
    "and still show us mostly ceiling, because some traditions "
    "outlive technology."
)


def main() -> None:
    """Write the prediction to the harness output file."""
    if not 1 <= len(PREDICTION) <= 160:
        raise ValueError("prediction must be 1 to 160 characters")
    if "\n" in PREDICTION:
        raise ValueError("prediction must be one line")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
