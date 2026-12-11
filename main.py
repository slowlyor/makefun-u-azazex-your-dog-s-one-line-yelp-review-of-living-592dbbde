"""A dog's one-line Yelp review of living with its owner.

The joke is built from one household seen from floor level:
the rating up front, a complaint in the middle, and the reason
the reviewer keeps coming back at the end.
"""

import os

# Final line, tightened after a first run: the complaint is one exact
# household habit (midnight salmon, eaten over the sink), and the reason
# for coming back is the thunder-night bed swap. "Would panic again"
# lands the Yelp verdict in the dog's own terms.
REVIEW = (
    "★★★☆☆ He reheats salmon at midnight and eats over the sink "
    "like a raccoon with a mortgage, yet in thunder he takes the "
    "floor, I take the bed. Flawed service, devoted staff. "
    "Would panic again."
)


def main() -> None:
    """Write the single review line to the output file."""
    assert 1 <= len(REVIEW) <= 199, f"review is {len(REVIEW)} chars"
    assert "\n" not in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
