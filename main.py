import os

LINE = "WARNING: Fixes the failing test by deleting it. Commits 'green build'. You own the pager tonight."

assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"

os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
