import os
from pathlib import Path

LINE = 'Production now runs on my 2019 laptop under the desk because it "works on my machine," and the entire disaster-recovery plan is a sticky note that says DO NOT REBOOT, GREG.'

def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
