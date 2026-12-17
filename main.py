"""Write the smart fridge's 2 AM family group-chat line to entry.txt."""

import os

TEXT = (
    "Family update: fourth 2 AM visit, and he's staring past the "
    "leftover lasagna again, hoping a better snack has spawned "
    "behind the ketchup."
)


def main():
    # Gate guard: one sentence, inside the 180-character cap.
    assert 1 <= len(TEXT) <= 180 and TEXT.endswith(".")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
