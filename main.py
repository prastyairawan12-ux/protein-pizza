"""Write the "Pitch the 1 kg High-Protein Pizza" bounty entry to /output/entry.txt.

The entry line is written byte-for-byte, exactly as submitted, with explicit
UTF-8 encoding. The script enforces the bounty length gate (1-600
characters) before writing and verifies the file afterwards by reading it
back and comparing it to the line.
"""

from pathlib import Path

# The exact submission line. Do not edit this string.
LINE = "Skip the sad chicken-and-rice. This 1 kg pizza delivers serious protein in every slice - gym food that finally tastes like Friday night."

# Bounty length gate: the entry must be between 1 and 600 characters.
MIN_LENGTH = 1
MAX_LENGTH = 600

OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(line: str) -> None:
    """Check the entry line against the bounty length gate.

    Raises:
        ValueError: If the line is empty or longer than the gate allows.
    """
    length = len(line)
    if length < MIN_LENGTH:
        raise ValueError(
            f"entry line is empty; bounty gate requires {MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    if length > MAX_LENGTH:
        raise ValueError(
            f"entry line is {length} characters; bounty gate allows at most {MAX_LENGTH}"
        )


def main() -> None:
    """Write LINE to OUTPUT_PATH (UTF-8) and verify the write by reading it back."""
    validate_line(LINE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        f.write(LINE)

    # Verify-after-write: read the file back and compare it exactly.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError(
            f"verify-after-write failed: {OUTPUT_PATH} content does not match the entry line"
        )

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
