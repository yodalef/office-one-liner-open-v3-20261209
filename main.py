import os

# One office-life joke for the make.fun bounty: the coffee machine gives up,
# and the team finds a worse replacement to rally around.
# The twist lands on the last two words, so the setup stays lean.
JOKE_LINE = (
    "Our coffee machine broke on Monday, and by Friday the whole office had "
    "unionised around the vending machine, which only dispenses lukewarm tea "
    "and regret."
)
MAX_CHARS = 280


def main():
    line = JOKE_LINE.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError("entry must be 1 to 280 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} characters to entry.txt")


if __name__ == "__main__":
    main()
