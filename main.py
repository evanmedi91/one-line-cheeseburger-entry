"""Smash, Salt, Flip, Cheese -- writes the entry text to /output/entry.txt."""
import os

TEXT = 'Smash a 45 g beef ball thin on a hot griddle, salt, flip, American cheese, into a toasted bun with ketchup, mustard, diced onion and two pickle slices.'
LIMIT = 160


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
