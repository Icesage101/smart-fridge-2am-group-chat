"""Smart fridge group-chat line for the fourth 2 AM door opening."""

import os

LINE = (
    "Fourth time at 2 AM, bathed in my cold glow: the cheesecake "
    "hasn't moved, your willpower has, and yes, I told the group chat."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
