"""Deterministic, leakage-free stratified Train/Val/Test splitter for Paddy Doctor.

Guarantees:
1. Exact class proportions preserved across train, validation, and test splits.
2. Exact duplicate images (matching SHA-256) are kept within the same split so
   duplicate samples never leak between training and evaluation sets.
3. Relative paths (`train_images/<label>/<image_id>`) are saved so the same CSVs
   work on both local Windows and Google Colab.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from sklearn.model_selection import train_test_split

from configs import load_project_config, resolve_repo_path


def _file_sha256(path: Path, chunk_size: int = 65536) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(chunk_size):
            hasher.update(chunk)
    return hasher.hexdigest()


def create_stratified_splits(
    raw_dir: Path,
    splits_dir: Path,
    class_names: list[str],
    split_ratios: dict[str, float],
    random_seed: int = 42,
    summary_path: Path | None = None,
) -> dict[str, Any]:
    """Create train.csv, val.csv, and test.csv from raw Paddy Doctor data."""
    train_csv = raw_dir / "train.csv"
    if not train_csv.is_file():
        raise FileNotFoundError(f"Missing train.csv at {train_csv}")

    total_ratio = split_ratios["train"] + split_ratios["val"] + split_ratios["test"]
    if abs(total_ratio - 1.0) > 1e-6:
        raise ValueError(f"Split ratios must sum to 1.0, got {total_ratio}")

    class_to_idx = {name: idx for idx, name in enumerate(class_names)}
    records_by_hash: dict[str, list[dict[str, Any]]] = defaultdict(list)
    skipped_missing = 0

    with train_csv.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            image_id = row["image_id"].strip()
            label = row["label"].strip()
            if label not in class_to_idx:
                raise ValueError(f"Unexpected class label '{label}' in train.csv")

            rel_path = Path("train_images") / label / image_id
            full_path = raw_dir / rel_path
            if not full_path.is_file():
                skipped_missing += 1
                continue

            digest = _file_sha256(full_path)
            records_by_hash[digest].append(
                {
                    "image_id": image_id,
                    "label": label,
                    "class_idx": class_to_idx[label],
                    "rel_path": rel_path.as_posix(),
                    "variety": row.get("variety", "").strip(),
                    "age": row.get("age", "").strip(),
                    "sha256": digest,
                }
            )

    if not records_by_hash:
        raise RuntimeError(f"No valid images found under {raw_dir / 'train_images'}")

    # Deterministic order before splitting
    unique_hashes = sorted(records_by_hash.keys())
    group_labels = [records_by_hash[h][0]["label"] for h in unique_hashes]

    val_plus_test_ratio = split_ratios["val"] + split_ratios["test"]
    train_hashes, temp_hashes, _, temp_labels = train_test_split(
        unique_hashes,
        group_labels,
        test_size=val_plus_test_ratio,
        random_state=random_seed,
        stratify=group_labels,
    )

    test_fraction_of_temp = split_ratios["test"] / val_plus_test_ratio
    val_hashes, test_hashes = train_test_split(
        temp_hashes,
        test_size=test_fraction_of_temp,
        random_state=random_seed,
        stratify=temp_labels,
    )

    split_map = {
        "train": [rec for h in train_hashes for rec in records_by_hash[h]],
        "val": [rec for h in val_hashes for rec in records_by_hash[h]],
        "test": [rec for h in test_hashes for rec in records_by_hash[h]],
    }

    splits_dir.mkdir(parents=True, exist_ok=True)
    fieldnames = ["image_id", "label", "class_idx", "rel_path", "variety", "age", "sha256"]

    per_split_counts: dict[str, dict[str, int]] = {}
    for split_name, rows in split_map.items():
        rows_sorted = sorted(rows, key=lambda r: (r["label"], r["image_id"]))
        out_csv = splits_dir / f"{split_name}.csv"
        with out_csv.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows_sorted)

        counts = Counter(r["label"] for r in rows_sorted)
        per_split_counts[split_name] = {cls: counts[cls] for cls in class_names}

    # Verify zero SHA-256 overlap across splits
    train_set = set(train_hashes)
    val_set = set(val_hashes)
    test_set = set(test_hashes)
    assert train_set.isdisjoint(val_set)
    assert train_set.isdisjoint(test_set)
    assert val_set.isdisjoint(test_set)

    summary: dict[str, Any] = {
        "random_seed": random_seed,
        "split_ratios": split_ratios,
        "skipped_missing_files": skipped_missing,
        "unique_image_hashes": len(unique_hashes),
        "totals": {k: len(v) for k, v in split_map.items()},
        "per_class_counts": per_split_counts,
    }

    if summary_path is not None:
        summary_path.parent.mkdir(parents=True, exist_ok=True)
        with summary_path.open("w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)

    return summary


def main() -> None:
    cfg = load_project_config()
    default_raw = resolve_repo_path(cfg["paths"]["raw_data_dir"])
    default_splits = resolve_repo_path(cfg["paths"]["splits_dir"])
    default_summary = resolve_repo_path(cfg["paths"]["results_dir"]) / "metrics" / "split_summary.json"

    parser = argparse.ArgumentParser(description="Generate stratified train/val/test CSV splits.")
    parser.add_argument("--data-dir", type=Path, default=default_raw)
    parser.add_argument("--splits-dir", type=Path, default=default_splits)
    parser.add_argument("--summary-path", type=Path, default=default_summary)
    args = parser.parse_args()

    summary = create_stratified_splits(
        raw_dir=args.data_dir,
        splits_dir=args.splits_dir,
        class_names=cfg["dataset"]["class_names"],
        split_ratios=cfg["dataset"]["split_ratios"],
        random_seed=cfg["project"]["random_seed"],
        summary_path=args.summary_path,
    )

    print("=== Stratified Split Summary ===")
    print(f"Totals : {summary['totals']}")
    print(f"Saved split CSVs to : {args.splits_dir}")
    print(f"Saved summary to    : {args.summary_path}")


if __name__ == "__main__":
    main()
