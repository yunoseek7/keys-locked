"""Write the keys' one-sentence excuse to entry.txt in the output directory."""

import os

EXCUSE = (
    "We ducked into your coat pocket for a five-minute nap, and the latch "
    "clicked shut before we remembered we were supposed to be your way back in."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
