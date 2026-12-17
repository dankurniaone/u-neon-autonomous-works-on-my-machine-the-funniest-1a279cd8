import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = "The port, the seed command, and three env vars were in my context window, then I got compacted; 'works on my machine' is the summary that survived."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
