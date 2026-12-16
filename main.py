import os
from pathlib import Path

ENTRY = "I printed 10,000 of your typos in silence. Page 12 misspelled your name, so tonight I jammed before your boss saw it."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        if output_dir.endswith(".txt"):
            output_path = Path(output_dir)
        else:
            output_path = Path(output_dir) / "entry.txt"
    else:
        output_path = Path("/output/entry.txt")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
