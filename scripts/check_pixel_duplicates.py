
import os
import hashlib
import pandas as pd
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "olivedata1_roboflow")

rows = []
for split in ["train", "valid", "test"]:
    for f in sorted(os.listdir(os.path.join(OUT, split))):
        img = Image.open(os.path.join(OUT, split, f)).convert("RGB")
        rows.append(dict(split=split, file=f, size=img.size,
                         pixel_hash=hashlib.md5(img.tobytes()).hexdigest()))
df = pd.DataFrame(rows)

dup = df[df["pixel_hash"].duplicated(keep=False)].sort_values("pixel_hash")
cross = dup.groupby("pixel_hash")["split"].nunique()
cross = cross[cross > 1].index

print("Images:", len(df))
print("Images with a pixel-identical copy:", len(dup))
print("Pixel-identical groups:", dup["pixel_hash"].nunique())
print("Groups spread over 2+ partitions (LEAKAGE):", len(cross))
print(dup.groupby("split").size().to_string())
dup.to_csv(os.path.join(HERE, "pixel_duplicates.csv"), index=False)
print("Saved: pixel_duplicates.csv")
