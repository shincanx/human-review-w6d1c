"""One-line review of being human, written to the make.fun output dir."""

import os

ENTRY = (
    "Customer support never answers, knees creak like old stairs, and "
    "autocorrect keeps embarrassing me in group chats. ★★☆☆☆"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
