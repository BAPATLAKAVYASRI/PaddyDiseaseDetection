"""Dataset validation and integrity auditing for Paddy Doctor.

Checks:
1. Presence of `train.csv` and `train_images/`
2. Alignment of labels against `project_config.json` (10 classes)
3. Missing or unreadable/corrupt image files
4. Exact byte-level duplicates via SHA-256 hashing (to prevent split leakage)
5. Image dimensions and color modes
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from PIL import Image, UnidentifiedImageError

from configs import load_project_config, resolve_repo_path


def compute_sha256(file_path: Path, chunk_size: int = 65536) -> str:
    """Compute SHA-256 hex digest for an image file."""
    hasher = hashlib.sha256()
    with file_path.open("rb") as f:
        while chunk := f.read(chunk_size):
            hasher.update(chunk)
    return hasher.hexdigest()


def inspect_image(image_path: Path) -> tuple[bool, str | None, tuple[int, int] | None, str | None]:
    """Verify an image is readable and return (is_valid, error, (width, height), mode)."""
    try:
        with Image.open(image_path) as img:
            img.verify()
        with Image.open(image_path) as img:
            return True, None, img.size, img.mode
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        return False, str(exc), None, None


def validate_paddy_dataset(
    raw_dir: Path,
    expected_classes: list[str],
    output_report_path: Path | None = None,
) -> dict[str, Any]:
    """Audit train.csv and train_images/ and return a structured summary report."""
    train_csv = raw_dir / "train.csv"
    train_images_dir = raw_dir / "train_images"

    if not train_csv.is_file():
        raise FileNotFoundError(f"Missing train.csv at {train_csv}")
    if not train_images_dir.is_dir():
        raise FileNotFoundError(f"Missing train_images/ directory at {train_images_dir}")

    class_counts: Counter[str] = Counter()
    unexpected_labels: Counter[str] = Counter()
    missing_files: list[str] = []
    corrupt_files: list[dict[str, str]] = []
    resolution_counts: Counter[str] = Counter()
    mode_counts: Counter[str] = Counter()
    hash_to_records: dict[str, list[dict[str, str]]] = defaultdict(list)

    expected_set = set(expected_classes)
    total_rows = 0

    with train_csv.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        required_cols = {"image_id", "label"}
        if not reader.fieldnames or not required_cols.issubset(set(reader.fieldnames)):
            raise ValueError(
                f"train.csv must contain columns {required_cols}, got {reader.fieldnames}"
            )

        for row in reader:
            total_rows += 1
            image_id = row["image_id"].strip()
            label = row["label"].strip()

            if label not in expected_set:
                unexpected_labels[label] += 1
            class_counts[label] += 1

            rel_path = Path("train_images") / label / image_id
            full_path = raw_dir / rel_path
            if not full_path.is_file():
                missing_files.append(rel_path.as_posix())
                continue

            is_valid, err, size, mode = inspect_image(full_path)
            if not is_valid:
                corrupt_files.append({"path": rel_path.as_posix(), "error": err or "unknown"})
                continue

            if size is not None:
                resolution_counts[f"{size[0]}x{size[1]}"] += 1
            if mode is not None:
                mode_counts[mode] += 1

            digest = compute_sha256(full_path)
            hash_to_records[digest].append({"path": rel_path.as_posix(), "label": label})

    duplicate_groups = [
        {"sha256": digest, "files": recs}
        for digest, recs in hash_to_records.items()
        if len(recs) > 1
    ]
    missing_expected_classes = [c for c in expected_classes if class_counts[c] == 0]

    report: dict[str, Any] = {
        "raw_dir": str(raw_dir),
        "total_csv_rows": total_rows,
        "valid_images": total_rows - len(missing_files) - len(corrupt_files),
        "missing_files_count": len(missing_files),
        "missing_files_sample": missing_files[:20],
        "corrupt_files_count": len(corrupt_files),
        "corrupt_files_sample": corrupt_files[:20],
        "unexpected_labels": dict(unexpected_labels),
        "missing_expected_classes": missing_expected_classes,
        "class_distribution": {cls: class_counts[cls] for cls in expected_classes},
        "image_modes": dict(mode_counts),
        "top_resolutions": dict(resolution_counts.most_common(10)),
        "exact_duplicate_groups_count": len(duplicate_groups),
        "exact_duplicate_groups_sample": duplicate_groups[:10],
    }

    if output_report_path is not None:
        output_report_path.parent.mkdir(parents=True, exist_ok=True)
        with output_report_path.open("w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

    return report


def main() -> None:
    cfg = load_project_config()
    default_raw = resolve_repo_path(cfg["paths"]["raw_data_dir"])
    default_report = resolve_repo_path(cfg["paths"]["results_dir"]) / "metrics" / "dataset_audit.json"

    parser = argparse.ArgumentParser(description="Validate Paddy Doctor dataset integrity.")
    parser.add_argument("--data-dir", type=Path, default=default_raw)
    parser.add_argument("--report-path", type=Path, default=default_report)
    args = parser.parse_args()

    report = validate_paddy_dataset(
        raw_dir=args.data_dir,
        expected_classes=cfg["dataset"]["class_names"],
        output_report_path=args.report_path,
    )

    print("=== Paddy Doctor Dataset Audit ===")
    print(f"Total rows in train.csv : {report['total_csv_rows']}")
    print(f"Valid readable images   : {report['valid_images']}")
    print(f"Missing files           : {report['missing_files_count']}")
    print(f"Corrupt files           : {report['corrupt_files_count']}")
    print(f"Exact duplicate groups  : {report['exact_duplicate_groups_count']}")
    print(f"Saved audit report to   : {args.report_path}")


if __name__ == "__main__":
    main()
