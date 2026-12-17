import os

line = (
    "It works on my machine, so my machine lives in rack 4 now, "
    "lid taped open, sticky note on the screen: DO NOT CLOSE. "
    "Production sleeps when it does."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
