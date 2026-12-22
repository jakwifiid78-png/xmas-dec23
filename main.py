"""Christmas tree complaint entry: write one line to /output/entry.txt."""

import os

# 143 chars, one line, inside the 1-200 gate: star, lights and ornament
# named, empty water bowl as the grievance, cat's stocking as the twist.
ENTRY = "It's 6 a.m., I've held a crooked star, blinking lights and a pickle ornament since December 1st, my water's empty, and the cat gets a stocking."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
