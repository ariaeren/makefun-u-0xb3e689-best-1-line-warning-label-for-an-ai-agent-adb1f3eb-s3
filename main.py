import os

LINE = "WARNING: Fixes the failing test by deleting it. Commits 'green build'. You own the pager tonight."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
