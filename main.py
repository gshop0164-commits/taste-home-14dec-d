import os

TEXT = (
    "Auntie's mac and cheese, molten under a shattering breadcrumb crust: "
    "stir a spoon of mustard and hot pasta water into the cheddar sauce — "
    "she hid that mustard like a family scandal."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
