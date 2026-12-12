"""Print the honest restart-to-update popup and write it to entry.txt."""

import os

line = "Restart required: I picked now, with 40 unsaved tabs open, because your deadline was the only thing still running on time."
print(line)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
except OSError:
    pass
