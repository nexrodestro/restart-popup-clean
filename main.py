import os

LINE = (
    "Restart now to finish installing: the fan will scream, the percentage "
    "will freeze at 87%, your 40 tabs will restore as 40 blank pages, and "
    "your unsaved doc gets a memorial service."
)

assert 1 <= len(LINE) <= 199, len(LINE)
assert "\n" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
