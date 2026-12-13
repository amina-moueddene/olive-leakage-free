import os
import shutil
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "olivedata1")              # original dataset (contains train/ and test/)
OUT = os.path.join(HERE, "olivedata1_roboflow")      # output folder for Roboflow
SPLIT_NAMES = {"train": "train", "val": "valid", "test": "test"}

df = pd.read_csv(os.path.join(HERE, "groups_and_splits.csv"))
shutil.rmtree(OUT, ignore_errors=True)

missing = 0
for _, r in df.iterrows():
    src = os.path.join(ROOT, *r["rel_path"].split("/"))
    if not os.path.exists(src):
        missing += 1
        continue
    ext = os.path.splitext(src)[1].lower()
    ext = ".jpg" if ext in (".jfif", ".jpeg") else ext   # .jfif is JPEG; Roboflow may reject it
    dst_dir = os.path.join(OUT, SPLIT_NAMES[r["split"]])
    os.makedirs(dst_dir, exist_ok=True)
    cls = r["label_name"].split(" (")[0].replace(" ", "-")   # e.g. 3_Sooty-mould_<md5>.jpg
    shutil.copy(src, os.path.join(dst_dir, f"{r['label']}_{cls}_{r['md5']}{ext}"))

for s in ["train", "valid", "test"]:
    print(f"{s:24s}", len(os.listdir(os.path.join(OUT, s))), "images")
print("Missing files:", missing, "(should be 0)")
print("Expected: train 1008, valid 205, test 190")