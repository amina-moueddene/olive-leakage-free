# Leakage-free, box-annotated evaluation of olive disease detection

Code and data accompanying the article:

> A. Moueddene, M. Aatila, A. Balhag, O. Achbarou, A. Ikidid, M. Lachgar. *A Leakage-Free, Box-Annotated Dataset and Evaluation Protocol for Olive Disease Detection, with a Multiplatform Field Application.* Submitted to *Computers and Electronics in Agriculture*.

## What this repository contains

| Folder | Content |
|---|---|
| `data/olivedata1/` | Audit of the 3180 files of *olivedata1*: MD5 hash of every file (`all_files_md5.csv`), exact duplicates (`duplicates.csv`), label conflicts (`label_conflicts.csv`), pixel-identical pairs (`pixel_duplicates.csv`), and the similarity groups and leakage-free partitions 1008/205/190 (`groups_and_splits.csv`). |
| `data/olivedata1/annotations_yolo.zip` | The 3200 bounding boxes in YOLO format (1394 images, 7 classes), with `index.csv`, `data.yaml` and a README. File names are `<label>_<class>_<md5>.txt`. Unzip before use. |
| `data/external/` | Audit of the external dataset of Uğuz and Uysal (2021): MD5, original split, similarity groups and maximum similarity to *olivedata1* (`external_release.csv`), and the leaf boxes of the 2243 healthy and peacock spot images in YOLO format (`annotations_yolo.zip`). |
| `notebooks/` | `01_classification_and_external.ipynb`: audit, grouping, MobileNetV2 and EfficientNet-B0, grouped cross-validation, TFLite export, external evaluation, open-set test and diagnostic experiments. `02_detection_yolov8.ipynb`: YOLOv8n/YOLOv8s training, test and external evaluation. Both were run on Kaggle (GPU). |
| `scripts/` | `prepare_roboflow.py` (builds the Roboflow import folders from `groups_and_splits.csv`), `check_pixel_duplicates.py`. |
| `results/` | Tables and JSON files with the main results reported in the article. | `docs/ANNOTATION_RULES.md` | The bounding-box annotation rules. |
| `models/` | See `models/README.md` (weights are attached to the GitHub release). |

## Images

The images are **not** redistributed here.

- *olivedata1*: available from the corresponding author upon reasonable request. Every file is identified by its MD5 hash, so the partitions and annotations can be matched to the images.
- External dataset: available from its authors, <https://github.com/sinanuguz/CNN_olive_dataset> (Uğuz and Uysal, 2021).

## Reproducing the results

1. Obtain the images and place *olivedata1* as `olivedata1/train` and `olivedata1/test`.
2. Run `notebooks/01_classification_and_external.ipynb` (Kaggle GPU, ~2–3 h).
3. Run `scripts/prepare_roboflow.py`, or directly use the boxes of `data/olivedata1/annotations_yolo.zip` with the images renamed by MD5, then run `notebooks/02_detection_yolov8.ipynb`.

Python packages: see `requirements.txt`.

## Licence

Code: MIT (see `LICENSE`). Annotations and audit tables: CC BY 4.0.

## Contact

Amina Moueddene — a.moueddene0140@uca.ac.ma
