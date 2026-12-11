"""Dataset acquisition helper for the Paddy Doctor dataset.

Supports downloading via the free Kaggle CLI (competition: paddy-disease-classification)
or verifying a manually downloaded/extracted copy in local Windows or Google Colab.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import zipfile
from pathlib import Path

from configs import load_project_config, resolve_repo_path

KAGGLE_COMPETITION = "paddy-disease-classification"


def extract_zip(zip_path: Path, dest_dir: Path) -> None:
    """Extract a downloaded dataset zip archive into dest_dir."""
    if not zip_path.exists():
        raise FileNotFoundError(f"Zip archive not found: {zip_path}")
    dest_dir.mkdir(parents=True, exist_ok=True)
    print(f"Extracting {zip_path} -> {dest_dir} ...")
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(dest_dir)
    print("Extraction complete.")


def download_via_kaggle(dest_dir: Path, force: bool = False) -> Path:
    """Download Paddy Doctor dataset using the official Kaggle CLI."""
    kaggle_bin = shutil.which("kaggle")
    if kaggle_bin is None:
        raise RuntimeError(
            "Kaggle CLI (`kaggle`) was not found in PATH.\n"
            "Install it with `pip install kaggle`, place your free Kaggle API token "
            "at ~/.kaggle/kaggle.json (Windows: %USERPROFILE%\\.kaggle\\kaggle.json), "
            "and accept the competition rules at:\n"
            f"  https://www.kaggle.com/competitions/{KAGGLE_COMPETITION}/rules"
        )

    dest_dir.mkdir(parents=True, exist_ok=True)
    zip_path = dest_dir / f"{KAGGLE_COMPETITION}.zip"

    if zip_path.exists() and not force:
        print(f"Found existing archive at {zip_path}; skipping download.")
    else:
        cmd = [
            kaggle_bin,
            "competitions",
            "download",
            "-c",
            KAGGLE_COMPETITION,
            "-p",
            str(dest_dir),
        ]
        if force:
            cmd.append("--force")
        print("Running:", " ".join(cmd))
        subprocess.run(cmd, check=True)

    extract_zip(zip_path, dest_dir)
    return dest_dir


def verify_raw_layout(raw_dir: Path) -> bool:
    """Check whether expected Paddy Doctor files exist in raw_dir."""
    train_csv = raw_dir / "train.csv"
    train_images = raw_dir / "train_images"
    ok = train_csv.is_file() and train_images.is_dir()
    print(f"Raw directory check ({raw_dir}):")
    print(f"  - train.csv    : {'FOUND' if train_csv.is_file() else 'MISSING'}")
    print(f"  - train_images/: {'FOUND' if train_images.is_dir() else 'MISSING'}")
    return ok


def main() -> None:
    cfg = load_project_config()
    default_raw = resolve_repo_path(cfg["paths"]["raw_data_dir"])

    parser = argparse.ArgumentParser(
        description="Download or verify the Paddy Doctor dataset."
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=default_raw,
        help="Target directory for raw Paddy Doctor files.",
    )
    parser.add_argument(
        "--method",
        choices=["verify", "kaggle", "extract"],
        default="verify",
        help="Action: verify existing files, download via Kaggle CLI, or extract a local zip.",
    )
    parser.add_argument(
        "--zip-path",
        type=Path,
        default=None,
        help="Path to manually downloaded paddy-disease-classification.zip (for --method extract).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force re-download when using --method kaggle.",
    )
    args = parser.parse_args()

    if args.method == "kaggle":
        download_via_kaggle(args.data_dir, force=args.force)
    elif args.method == "extract":
        if args.zip_path is None:
            raise ValueError("--zip-path is required when --method extract is used.")
        extract_zip(args.zip_path, args.data_dir)

    if not verify_raw_layout(args.data_dir):
        raise SystemExit(
            "\nDataset layout incomplete. Download from Kaggle:\n"
            f"  https://www.kaggle.com/competitions/{KAGGLE_COMPETITION}/data\n"
            f"and extract `train.csv` and `train_images/` into: {args.data_dir}"
        )


if __name__ == "__main__":
    main()
