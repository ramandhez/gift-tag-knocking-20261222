"""Gift tag generator for the makefun entries."""

from pathlib import Path

TAG = "To Sam: If it starts knocking from the inside again, just give it the spare keys."


def get_output_path() -> Path:
    """Return the Path object for the output entry file."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    """Write the gift tag to the output file and print it."""
    output_path = get_output_path()
    output_path.write_text(TAG, encoding="utf-8")
    print(TAG)


if __name__ == "__main__":
    main()
