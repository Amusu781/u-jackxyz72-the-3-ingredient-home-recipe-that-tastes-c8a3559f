import os
import shutil

ENTRY = "Brown 3 tbsp butter until nutty, toss through 200g spaghetti and a snowfall of pecorino \u2014 silky, salty, tastes like a \u00a320 plate from a candlelit trattoria."

OUT = os.environ.get("MAKEFUN_OUT", "/output")
os.makedirs(OUT, exist_ok=True)
for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

assert "\n" not in ENTRY
assert len(ENTRY) <= 160
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
