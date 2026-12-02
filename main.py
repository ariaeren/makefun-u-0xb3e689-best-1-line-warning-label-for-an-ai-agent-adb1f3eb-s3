import os

LINE = "WARNING: Autonomous agent. Has root, your wallet, and unlimited confidence. Do not leave unattended near production, money, or a Friday deploy."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
