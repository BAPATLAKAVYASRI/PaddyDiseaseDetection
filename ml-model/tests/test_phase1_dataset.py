"""Unit tests for Phase 1 dataset validation and stratified splitting logic."""

from __future__ import annotations

import csv
import importlib.util
from pathlib import Path

import pytest


def _has_package(name: str) -> bool:
    return importlib.util.find_spec(name) is not None


@pytest.mark.skipif(
    not (_has_package("PIL") and _has_package("sklearn")),
    reason="Requires Pillow and scikit-learn installed in the active Python environment.",
)
def test_validate_and_split_prevents_duplicate_leakage(tmp_path: Path) -> None:
    from PIL import Image

    from dataset.data_split.create_splits import create_stratified_splits
    from dataset.validate_dataset import validate_paddy_dataset

    classes = ["blast", "normal"]
    raw_dir = tmp_path / "raw"
    rows: list[tuple[str, str]] = []

    # Create 20 distinct synthetic test images per class + 1 exact duplicate in 'blast'
    for cls_idx, cls_name in enumerate(classes):
        cls_dir = raw_dir / "train_images" / cls_name
        cls_dir.mkdir(parents=True, exist_ok=True)
        for i in range(20):
            img_name = f"{cls_name}_{i}.jpg"
            img = Image.new("RGB", (32, 32), color=(cls_idx * 100 + i, i * 5, 50))
            img.save(cls_dir / img_name, format="JPEG")
            rows.append((img_name, cls_name))

    # Copy blast_0.jpg bytes verbatim as blast_dup.jpg
    dup_src = raw_dir / "train_images" / "blast" / "blast_0.jpg"
    dup_dst = raw_dir / "train_images" / "blast" / "blast_dup.jpg"
    dup_dst.write_bytes(dup_src.read_bytes())
    rows.append(("blast_dup.jpg", "blast"))

    with (raw_dir / "train.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["image_id", "label"])
        writer.writerows(rows)

    report = validate_paddy_dataset(raw_dir=raw_dir, expected_classes=classes)
    assert report["total_csv_rows"] == 41
    assert report["valid_images"] == 41
    assert report["missing_files_count"] == 0
    assert report["corrupt_files_count"] == 0
    assert report["exact_duplicate_groups_count"] == 1

    splits_dir = tmp_path / "splits"
    summary = create_stratified_splits(
        raw_dir=raw_dir,
        splits_dir=splits_dir,
        class_names=classes,
        split_ratios={"train": 0.70, "val": 0.15, "test": 0.15},
        random_seed=42,
    )
    assert sum(summary["totals"].values()) == 41

    # Confirm blast_0.jpg and blast_dup.jpg landed in the exact same split
    split_assignments: dict[str, str] = {}
    for split_name in ("train", "val", "test"):
        with (splits_dir / f"{split_name}.csv").open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                split_assignments[row["image_id"]] = split_name

    assert split_assignments["blast_0.jpg"] == split_assignments["blast_dup.jpg"]
