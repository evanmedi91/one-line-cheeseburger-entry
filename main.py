import os
from pathlib import Path

ENTRY = "Smash an 80/20 beef ball paper-thin on ripping-hot cast iron until lacy-edged, salt well, flip once a dark crust forms, drape with American cheese, pile onto a butter-toasted potato bun with pickles and tangy secret sauce, rest one minute, and devour while juicy, salty, and crisp."

def main():
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
