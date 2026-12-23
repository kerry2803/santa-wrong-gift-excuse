"""Santa's funniest excuse for the wrong gift: one line to entry.txt."""
import os

ENTRY = 'Sorry, Tim Jr.: the list just said "Tim", so you get Tim Sr.\'s nose-hair trimmer. He gets the bike.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read-back guard: the judge reads exactly this file, so verify the
    # written text round-trips and stays inside the 1-200 character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY, "entry.txt did not round-trip"
    assert 1 <= len(written) <= 200, "entry outside the character gate"


if __name__ == "__main__":
    main()
